
#Save unaligned and reference files to variables for simplicity sake
UNALIGNED_FILE = "Input_Data/Unaligned_Files/{sample}.faa"
REFERENCE_FILE = "Input_Data/Reference_Files/{sample}.faa"

#Use global wildcard variable for sample names
SAMPLES, = glob_wildcards(UNALIGNED_FILE)
#List of aligners that we will use
ALIGNERS = ["omega", "muscle", "kalign", "mafft"]
#Lock threads to only 4 cores
THREADS = 4
#Do not include aligners in any {sample} names. Needs to not read that. 
wildcard_constraints:
    aligner = "omega|muscle|kalign|mafft"

#Final output is alignment score and benchmark score tsvs
rule all:
    input:
        "AlignmentScores.tsv",
        "BenchmarkSummary.tsv"

#Clean run to get rid of output data
rule clean:
    shell:
        "rm -rf output_data/ scores/ logs/ AlignmentScores.tsv BenchmarkSummary.tsv"

#Rule to run the alignmnets on clustal omega
rule run_omega_alignments:
    #Input is the unalgined file
    input:
        UNALIGNED_FILE
    #Output will be alignment file, add omega suffix to it
    output:
        "output_data/{sample}_omega.fa"
    #log the times 
    log:
        time="logs/time/{sample}_omega.log"
    #Lock job to four threads
    threads:THREADS
    #shell command to record time and run aligner
    shell:
        "/usr/bin/time -v -o {log.time} "
        "clustalo -i {input} -o {output} --threads {threads}"

#Rule to run muscle
rule run_muscle_alignments:
    #Unaligned files for input
    input:
        UNALIGNED_FILE
    #output alignment file with muscle suffix
    output:
        "output_data/{sample}_muscle.fa"
    #save time scores 
    log:
        time = "logs/time/{sample}_muscle.log"
    #lock at four threads
    threads: THREADS
    #run shell command
    shell:
        "/usr/bin/time -v -o {log.time} "
        "muscle -align {input} -output {output} -threads {threads}"

#run kalign 
rule run_kalign_alignments:
    #input is unaligned files
    input:
        UNALIGNED_FILE
    #output is kalign aligned files with kalign suffix for name
    output:
        "output_data/{sample}_kalign.fa"
    #log time 
    log:
        time="logs/time/{sample}_kalign.log"
    #lock threads
    threads: THREADS
    #run shell command
    shell:
        "/usr/bin/time -v -o {log.time} "
        "kalign -i {input} -o {output}"

#Run MAAFT alignment
rule run_MAAFT_alignments:
    #grab unaligned file
    input:
        UNALIGNED_FILE
    #output file is alignment with suffix
    output:
        "output_data/{sample}_mafft.fa"
    #lock to four threads
    threads: THREADS
    #log time
    log:
        time="logs/time/{sample}_mafft.log"
    #run shell command for alignment and time
    shell:
        "/usr/bin/time -v -o {log.time} "
        "mafft --thread {threads} {input} > {output}"

#rule to run phykit to score alignment
rule score_alignment:
    #input is alignment file and reference file
    input:
        aln = "output_data/{sample}_{aligner}.fa",
        ref = REFERENCE_FILE
    #output the score file with sample name and aligner suffix
    output:
        "scores/{sample}_{aligner}.tsv"
    #run phykit command from phykit tutorial four, get sum of pairs and column score
    shell:
        """
        sop=$(phykit sum_of_pairs_score {input.aln} -r {input.ref})
        cs=$(phykit column_score {input.aln} -r {input.ref})
        echo -e "{wildcards.sample}\t{wildcards.aligner}\t$sop\t$cs" > {output}
        """
#compile all scores from multiple score files
rule collect_scores:
    #input file is all the score files with sample and aligners as wildcards
    input:
        expand("scores/{sample}_{aligner}.tsv", sample=SAMPLES, aligner=ALIGNERS)
    #output is our alignmentscore summary
    output:
        "AlignmentScores.tsv"
    #use shell command to group everything together with header row
    shell:
        """
        echo -e "BAliBASE_id\taligner\tsop\tcs" > {output}
        cat {input} >> {output}
        """
#Compile all benchmark scores
rule collect_benchmarks:
    #take all log scores as input, sample name and aligner as wildcards
    input:
        expand("logs/time/{sample}_{aligner}.log", sample=SAMPLES, aligner=ALIGNERS)
    #output is benchmark summary
    output:
        "BenchmarkSummary.tsv"
    #run python to convert time to seconds, and then compile all time mem scores
    run:
        #convert time to seconds
        def to_Seconds(s):
            seconds = 0.0 #initialize with zero seconds
            for item in s.split(":"): #use colon to convert everything to seconds
                seconds = seconds * 60 + float(item) # grab item because its in minutes and multiple by sixty and add
            return seconds #return second variable
        #open first element as output
        with open(output[0], "w") as out:
            #write header row to output file
            out.write("BAliBASE_id\taligner\ttime_in_seconds\tmemory\n")
            #iterate through samples and aligners
            for sample in SAMPLES:
                for aligner in ALIGNERS:
                    #create empty dict to compile stats
                    stats = {}
                    #open log for each file
                    with open(f"logs/time/{sample}_{aligner}.log") as timeFile:
                        #iterate through each line
                        for line in timeFile:
                            #grab semicolon line 
                            if ": " in line:
                                #Split line base on variable 
                                label, value = line.strip().rsplit(": ", 1)
                                #tie label to value in dictionary
                                stats[label] = value
                    #convert time to second and use stats key to grab wall clock
                    time = to_Seconds(stats["Elapsed (wall clock) time (h:mm:ss or m:ss)"])
                    #convert memory to megabytes
                    memory = int(stats["Maximum resident set size (kbytes)"]) / 1024
                    #write output using f string, round to two decimal spots
                    out.write(f"{sample}\t{aligner}\t{time:.2f}\t{memory:.2f}\n")
