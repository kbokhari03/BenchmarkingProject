import sys #import libraries for command line
import argparse #import library for arg parse
import statistics 

#function to parse command line arguments
def check_arg(args=None):
    parser = argparse.ArgumentParser(description="<append description of what script does>")
    parser.add_argument("-i", "--input",
    help="input file",
    required=True)
    parser.add_argument("-o", "--output",
    help="output file",
    required=True)
    return parser.parse_args(args)

#retrieve command line arguments
arguments = check_arg(sys.argv[1:])
infile = arguments.input
outfile = arguments.output

#handle to access file and turn it into a list 
with open(infile, "r") as handle:
    fileContent = [line.strip() for line in handle]

idList = []



RV11omegaList = []
RV11kalignList = []
RV11muscleList = []
RV11maaftList = []

RV12omegaList = []
RV12kalignList = []
RV12muscleList = []
RV12maaftList = []

RV20omegaList = []
RV20kalignList = []
RV20muscleList = []
RV20maaftList = []

RV30omegaList = []
RV30kalignList = []
RV30muscleList = []
RV30maaftList = []

RV40omegaList = []
RV40kalignList = []
RV40muscleList = []
RV40maaftList = []

RV50omegaList = []
RV50kalignList = []
RV50muscleList = []
RV50maaftList = []


RV11ListIDs = ["BALBS" + "0" + str(element) for element in range(2,40)]
RV12ListIDs = ["BALBS" + "0" + str(element) for element in range(40,84)]
RV20ListIDs = ["BALBS" + "0" + str(element) for element in range(84,100)]
for element in range(100,124):
    RV20ListIDs.append("BALBS" + str(element))
RV30ListIDs = ["BALBS" + str(element) for element in range(125,155)]
RV40ListIDs = ["BALBS" + str(element) for element in range(155,204)]
RV50ListIDs = ["BALBS" + str(element) for element in range(204,220)]

for line in fileContent:
    IDname = line.rstrip("\n").split("\t")[0]
    aligner = line.rstrip("\n").split("\t")[1]
    if IDname in RV11ListIDs and aligner == "omega":
        RV11omegaList.append(line)
    elif IDname in RV11ListIDs and aligner == "kalign":
        RV11kalignList.append(line)
    elif IDname in RV11ListIDs and aligner == "mafft":
        RV11maaftList.append(line)
    elif IDname in RV11ListIDs and aligner == "muscle":
        RV11muscleList.append(line)
    elif IDname in RV12ListIDs and aligner == "omega":
        RV12omegaList.append(line)
    elif IDname in RV12ListIDs and aligner == "kalign":
        RV12kalignList.append(line)
    elif IDname in RV12ListIDs and aligner == "mafft":
        RV12maaftList.append(line)
    elif IDname in RV12ListIDs and aligner == "muscle":
        RV12muscleList.append(line)
    elif IDname in RV20ListIDs and aligner == "omega":
        RV20omegaList.append(line)
    elif IDname in RV20ListIDs and aligner == "kalign":
        RV20kalignList.append(line)
    elif IDname in RV20ListIDs and aligner == "mafft":
        RV20maaftList.append(line)
    elif IDname in RV20ListIDs and aligner == "muscle":
        RV20muscleList.append(line)
    elif IDname in RV30ListIDs and aligner == "omega":
        RV30omegaList.append(line)
    elif IDname in RV30ListIDs and aligner == "kalign":
        RV30kalignList.append(line)
    elif IDname in RV30ListIDs and aligner == "mafft":
        RV30maaftList.append(line)
    elif IDname in RV30ListIDs and aligner == "muscle":
        RV30muscleList.append(line)
    elif IDname in RV40ListIDs and aligner == "omega":
        RV40omegaList.append(line)
    elif IDname in RV40ListIDs and aligner == "kalign":
        RV40kalignList.append(line)
    elif IDname in RV40ListIDs and aligner == "mafft":
        RV40maaftList.append(line)
    elif IDname in RV40ListIDs and aligner == "muscle":
        RV40muscleList.append(line)
    elif IDname in RV50ListIDs and aligner == "omega":
        RV50omegaList.append(line)
    elif IDname in RV50ListIDs and aligner == "kalign":
        RV50kalignList.append(line)
    elif IDname in RV50ListIDs and aligner == "mafft":
        RV50maaftList.append(line)
    elif IDname in RV50ListIDs and aligner == "muscle":
        RV50muscleList.append(line)



def averageSeconds(list):
    score = 0.0
    for line in list:
        element = line.rstrip("\n").split("\t")[2]
        score += float(element)
    average = score/len(list)
    return average


def averageMemory(list):
    memory = 0.0
    for line in list:
        element = line.rstrip("\n").split("\t")[3]
        memory += float(element)
    average = memory/len(list)
    return average

def averageTimeMem(list):
    timeList = []
    memList = []
    for line in list:
        mem = float(line.rstrip("\n").split("\t")[3])
        time = float(line.rstrip("\n").split("\t")[2])
        memList.append(mem)
        timeList.append(time)
    return str(round(statistics.mean(timeList),3)) + "\t" + str(round(statistics.mean(memList),3))





averageRV11OmegaMemTime = averageTimeMem(RV11omegaList)
averageRV11MuscleMemTime = averageTimeMem(RV11muscleList)
averageRV11MaaftMemTime = averageTimeMem(RV11maaftList)
averageRV11KalignMemTime = averageTimeMem(RV11kalignList)

averageRV12OmegaMemTime = averageTimeMem(RV12omegaList)
averageRV12MuscleMemTime = averageTimeMem(RV12muscleList)
averageRV12MaaftMemTime = averageTimeMem(RV12maaftList)
averageRV12KalignMemTime = averageTimeMem(RV12kalignList)

averageRV20OmegaMemTime = averageTimeMem(RV20omegaList)
averageRV20MuscleMemTime = averageTimeMem(RV20muscleList)
averageRV20MaaftMemTime = averageTimeMem(RV20maaftList)
averageRV20KalignMemTime = averageTimeMem(RV20kalignList)

averageRV30OmegaMemTime = averageTimeMem(RV30omegaList)
averageRV30MuscleMemTime = averageTimeMem(RV30muscleList)
averageRV30MaaftMemTime = averageTimeMem(RV30maaftList)
averageRV30KalignMemTime = averageTimeMem(RV30kalignList)

averageRV40OmegaMemTime = averageTimeMem(RV40omegaList)
averageRV40MuscleMemTime = averageTimeMem(RV40muscleList)
averageRV40MaaftMemTime = averageTimeMem(RV40maaftList)
averageRV40KalignMemTime = averageTimeMem(RV40kalignList)

averageRV50OmegaMemTime = averageTimeMem(RV50omegaList)
averageRV50MuscleMemTime = averageTimeMem(RV50muscleList)
averageRV50MaaftMemTime = averageTimeMem(RV50maaftList)
averageRV50KalignMemTime = averageTimeMem(RV50kalignList)

with open(outfile, "w") as f:
    f.write("Type of Alignment" + "\t" + "Aligner" + "\t" + "Time(seconds)" + "\t" + "Memory (megabytes)" + "\n")
    f.write( "<20 percent identity" + "\t" + "clustalOmega" +"\t" + str(averageRV11OmegaMemTime) + "\n")
    f.write( "<20 percent identity" + "\t" + "muscle" +"\t" + str(averageRV11MuscleMemTime) + "\n")
    f.write( "<20 percent identity" + "\t" + "maaft" +"\t" + str(averageRV11MaaftMemTime) + "\n")
    f.write( "<20 percent identity" + "\t" + "Kalign" +"\t" + str(averageRV11KalignMemTime) + "\n")
    f.write( ">20 percent identity" + "\t" + "clustalOmega" + "\t" +str(averageRV12OmegaMemTime) + "\n")
    f.write( ">20 percent identity" + "\t" + "muscle" + "\t" +str(averageRV12MuscleMemTime) + "\n")
    f.write( ">20 percent identity" + "\t" + "maaft" + "\t" +str(averageRV12MaaftMemTime) + "\n")
    f.write( ">20 percent identity" + "\t" + "Kalign" + "\t" +str(averageRV12KalignMemTime) + "\n")
    f.write( "Highly Diverged Orphan Seq." + "\t" + "clustalOmega" + "\t" + str(averageRV20OmegaMemTime) + "\n")
    f.write( "Highly Diverged Orphan Seq." + "\t" + "muscle" + "\t" +  str(averageRV20MuscleMemTime) + "\n")
    f.write( "Highly Diverged Orphan Seq." + "\t" + "maaft" + "\t" + str(averageRV20MaaftMemTime) + "\n")
    f.write( "Highly Diverged Orphan Seq." + "\t" + "Kalign" + "\t" + str(averageRV20KalignMemTime) + "\n")
    f.write( "Subgroups with <20 percent" + "\t" + "clustalOmega" + "\t" + str(averageRV30OmegaMemTime) + "\n")
    f.write( "Subgroups with <20 percent" + "\t" + "muscle" + "\t" + str(averageRV30MuscleMemTime) + "\n")
    f.write( "Subgroups with <20 percent" + "\t" + "maaft" + "\t" + str(averageRV30MaaftMemTime) + "\n")
    f.write( "Subgroups with <20 percent" + "\t" + "Kalign" + "\t" + str(averageRV30KalignMemTime) + "\n")
    f.write( "Sequences with N-C terminal extensions" + "\t" + "clustalOmega" + "\t" + str(averageRV40OmegaMemTime) + "\n")
    f.write( "Sequences with N-C terminal extensions" + "\t" + "muscle" + "\t" + str(averageRV40MuscleMemTime) + "\n")
    f.write( "Sequences with N-C terminal extensions" + "\t" + "maaft" + "\t" + str(averageRV40MaaftMemTime) + "\n")
    f.write( "Sequences with N-C terminal extensions" + "\t" + "Kalign" + "\t" + str(averageRV40KalignMemTime) + "\n")
    f.write( "Internal Insertions" + "\t" + "clustalOmega" + "\t" + str(averageRV50OmegaMemTime) + "\n")
    f.write( "Internal Insertions" + "\t" + "muscle" + "\t" + str(averageRV50MuscleMemTime) + "\n")
    f.write( "Internal Insertions" + "\t" + "maaft" + "\t" + str(averageRV50MaaftMemTime) + "\n")
    f.write( "Internal Insertions" + "\t" + "Kalign" + "\t" + str(averageRV50KalignMemTime) + "\n")

   
