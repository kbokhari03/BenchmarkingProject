# BenchmarkingProject
Repo for benchmarking various different Multiple Sequence Alignment (MSA) programs.

Hello! This README will include instruction on installing all the MSA alignment programs and other dependencies necessary for running our project. 

All unaligned and reference alignments were downloaded from this website: https://publish.illinois.edu/msaevaluation/balibase-benchmark-alignment-files/

This project will require the user to download various MSA programs. Instructions to installing the various MSA programs are listed as follows:

Conda and BioConda:
We highly recommend installing Conda and Bioconda for our benchmarking repo.  

Conda Installation Instructions:
In your terminal window, run the following commands:
```bash
curl -O https://repo.anaconda.com/archive/Anaconda3-2026.07-1-Linux-x86_64.sh
```
```bash
bash ~/Anaconda3-2026.07-1-Linux-x86_64.sh
```
Note: For this benchmarking project, the full Anaconda Distribution was installed. Miniconda should work  for this as well, however, the instructions are written with the full Anaconda distribution in mind.

Follow the prompts given and accept all the defaults.

Once Anaconda is done installing, close and re-open your terminal window.

To verify that Conda was successfully installed, run the command conda list. A list of installed packages should appear if installed correctly.

Bioconda:
Before installing Bioconda, verify that Conda is properly installed.

After verifying that Conda is installed, run these shell commands in the terminal.
```bash
conda config --add channels bioconda
conda config --add channels conda-forge
conda config --set channel_priority strict
```

Muscle: 
Note: Due to Muscle 5.3 not working properly with conda, we elected to use version 5.1 of Muscle. These instructions are for Muscle 5.1. 
To install Muscle, run the following shell command in your terminal:
```bash
conda install -c bioconda muscle=5.1
```
Phykit:
To install phykit, type in your bash shell:
```bash
conda install bioconda::phykit
```

MAAFT:
To install MAAFT, run the following shell command in your terminal:
```bash
conda install -c bioconda mafft
```

Clustal Omega:
To install Clustal Omega, run the following shell command in your terminal:
```bash
conda install -c bioconda clustalo
```

Kalign: 
To install Kalign, run the following shell command in your terminal:
```bash
conda install bioconda::kalign2
```
Snakemake:
Our benchmarking project uses Snakemake to run all the alignment tests in one simple Snakemake file. To install Snakemake via conda, run the following command:
```bash
conda create -c conda-forge -c bioconda -c nodefaults -n snakemake snakemake
```
You will have to activate a snakemake environment afterwards to run our snakemake file:
```bash
conda activate snakemake
```
Instructions for Running Programs:
To verify that the various installed programs have been installed correctly, you can run each of the programs on the sample input data we have in our input folder. The various commands for running each MSA is as follows:

MAAFT
To run MAAFT, type in your bash shell:
```bash
maaft --auto input.fasta > output.fasta
```
The auto tag will automatically determine which algorithm will be used to run the MSA on the input data.
input.fasta refers to a fasta file that contains the sequences you want to align.
This command will output a fasta file. 

Muscle:
To run Muscle, type in your bash shell:
```bash
muscle -align input.fasta -output aligned_output.fa
```
The align tag is the default algorithm that is used for Muscle.
Input.fasta refers to the input fasta file that contains the sequences to be aligned, and aligned_output.fa is the output file which contains the alignments.

Clustal Omega:
To run Clustal Omega, type in your bash shell:
```bash
clustalo -i input.fasta -o aligned_output.fasta
````
The -i refers to the input file, the -o refers to the output tag.

Kalign: 
To run Kalign, type in your bash shell:
```bash
kalign -i input.fasta -o output.fasta
```
The -i refers to the input file, the -o refers to your output file.

Phykit:
To run phykit, you will need the reference alignment and your alignment that you would want to score. This is the bash command to score a group of alignments compared to a reference alignment.
```bash
printf "alignment\tsop\tcs\n"
for alignment in BBA0001_query.*pair.faa; do
    sop=$(phykit sum_of_pairs_score "$alignment" -r BBA0001_reference.faa)
    cs=$(phykit column_score "$alignment" -r BBA0001_reference.faa)
    printf "%s\t%s\t%s\n" "$alignment" "$sop" "$cs"
done
```

Snakefile:
Our snakemake file will call all the MSAs on our balibase unaligned fasta file and output a text file with benchmarking stats for each alignment it performs. 

To run our snakemake file on any input data you would like to test, make a folder that says Input_Data, with two folders inside it, named Reference_Files and Unaligned_Files; place the unaligned files in the Unaligned files, and the reference files in the Reference_Files folder. This repo contains the files that we ran out pipeline on, if you want to add your own files, simply add it to the input and reference folders. Make sure the reference and unaligned files have the same file name, (Sample name).faa; otherwise it won't work. We recommend running the snakemake file with four cores, with the following command. 
```bash
snakemake --cores 4
```
Once the command is done, you will have a folder named output_data, which contains the alignment name and a suffix pertaining to the aligner used. You will also have two tab separated value files, one named BenchmarkSummary.tsv, and AlignmentScores.tsv. The AlignmentScores.tsv files will give you the alignment score (Sum of pairs score and Column Score) for each alignment file. The BenchmarkSummary.tsv files will contain the memory used and speed done for each alignment file. 

To delete all output files, you can use snakemake's clean rule. Enter the following command in the bash shell. 
```bash
snakemake --cores 4 clean
```

## Results:
Our scripts that we used to generate the final figures in our paper is located in the scripts folder. After we ran the snakemake pipeline and generated the raw AlignmentScores.tsv and the BenchmarkSummary.tsv files, we used helper scripts that we coded, in order to organize the results by scenario. These scripts can also be found in the scripts folder. The AlignmentScoreSummaryAlignerV2.tsv and BenchmarkScoresSummaryByAlignment.tsv are the final score reports with the scenarios added. The measurement_files folder contain various score reports that were created using the scripts. benchmarking.RMD is the final R file we used to generate our figures in the paper, which is located in the script folder. 

## Links to Tools:

Snakemake: https://snakemake.readthedocs.io/en/stable/

Kalign2 download: https://anaconda.org/channels/bioconda/packages/kalign2/overview

Muscle v5.1 download: https://anaconda.org/channels/bioconda/packages/muscle/overview

Clustal Omega download: https://anaconda.org/channels/bioconda/packages/clustalo/overview

MAAFT download: https://anaconda.org/channels/bioconda/packages/mafft/overview

Phykit download instructions: https://anaconda.org/channels/bioconda/packages/phykit/overview

