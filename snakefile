

UNALIGNED_FILE = "Input_Data/Unaligned_Files/{sample}.faa"
REFERENCE_FILE = "Input_Data/Reference_Files/{sample}.faa"

SAMPLES, = glob_wildcards(UNALIGNED_FILE)

ALIGNERS = ["omega", "muscle", "kalign", "mafft"]
THREADS = 4
wildcard_constraints:
    aligner = "omega|muscle|kalign|mafft"

rule all:
    input:
        "AlignmentScores.tsv",
        "BenchmarkSummary.tsv"

rule clean:
    shell:
        "rm -rf output_data/ scores/ logs/ AlignmentScores.tsv BenchmarkSummary.tsv"

rule run_omega_alignments:
    input:
        UNALIGNED_FILE
    output:
        "output_data/{sample}_omega.fa"
    log:
        time="logs/time/{sample}_omega.log"
    threads:THREADS
    shell:
        "/usr/bin/time -v -o {log.time} "
        "clustalo -i {input} -o {output} --threads {threads}"

rule run_muscle_alignments:
    input:
        UNALIGNED_FILE
    output:
        "output_data/{sample}_muscle.fa"
    log:
        time = "logs/time/{sample}_muscle.log"
    threads: THREADS
    shell:
        "/usr/bin/time -v -o {log.time} "
        "muscle -align {input} -output {output} -threads {threads}"

rule run_kalign_alignments:
    input:
        UNALIGNED_FILE
    output:
        "output_data/{sample}_kalign.fa"
    log:
        time="logs/time/{sample}_kalign.log"
    threads: THREADS
    shell:
        "/usr/bin/time -v -o {log.time} "
        "kalign -i {input} -o {output}"

rule run_MAAFT_alignments:
    input:
        UNALIGNED_FILE
    output:
        "output_data/{sample}_mafft.fa"
    threads: THREADS
    log:
        time="logs/time/{sample}_mafft.log"
    shell:
        "/usr/bin/time -v -o {log.time} "
        "mafft --thread {threads} {input} > {output}"

rule score_alignment:
    input:
        aln = "output_data/{sample}_{aligner}.fa",
        ref = REFERENCE_FILE
    output:
        "scores/{sample}_{aligner}.tsv"
    shell:
        """
        sop=$(phykit sum_of_pairs_score {input.aln} -r {input.ref})
        cs=$(phykit column_score {input.aln} -r {input.ref})
        echo -e "{wildcards.sample}\t{wildcards.aligner}\t$sop\t$cs" > {output}
        """

rule collect_scores:
    input:
        expand("scores/{sample}_{aligner}.tsv", sample=SAMPLES, aligner=ALIGNERS)
    output:
        "AlignmentScores.tsv"
    shell:
        """
        echo -e "BAliBASE_id\taligner\tsop\tcs" > {output}
        cat {input} >> {output}
        """

rule collect_benchmarks:
    input:
        expand("logs/time/{sample}_{aligner}.log", sample=SAMPLES, aligner=ALIGNERS)
    output:
        "BenchmarkSummary.tsv"
    run:
        def to_Seconds(s):
            seconds = 0.0
            for item in s.split(":"):
                seconds = seconds * 60 + float(item)
            return seconds

        with open(output[0], "w") as out:
            out.write("BAliBASE_id\taligner\ttime_in_seconds\tmemory\n")
            for sample in SAMPLES:
                for aligner in ALIGNERS:
                    stats = {}
                    with open(f"logs/time/{sample}_{aligner}.log") as t:
                        for line in t:
                            if ": " in line:
                                label, value = line.strip().rsplit(": ", 1)
                                stats[label] = value

                    time = to_Seconds(stats["Elapsed (wall clock) time (h:mm:ss or m:ss)"])
                    memory = int(stats["Maximum resident set size (kbytes)"]) / 1024

                    out.write(f"{sample}\t{aligner}\t{time:.2f}\t{memory:.2f}\n")