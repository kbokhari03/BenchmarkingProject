import sys #import libraries for command line
import argparse #import library for arg parse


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
    elif IDname in RV20ListIDs and aligner == "maaft":
        RV20maaftList.append(line)
    elif IDname in RV20ListIDs and aligner == "muscle":
        RV20muscleList.append(line)
    elif IDname in RV30ListIDs and aligner == "omega":
        RV30omegaList.append(line)
    elif IDname in RV30ListIDs and aligner == "kalign":
        RV30kalignList.append(line)
    elif IDname in RV30ListIDs and aligner == "maaft":
        RV30maaftList.append(line)
    elif IDname in RV30ListIDs and aligner == "muscle":
        RV30muscleList.append(line)
    elif IDname in RV40ListIDs and aligner == "omega":
        RV40omegaList.append(line)
    elif IDname in RV40ListIDs and aligner == "kalign":
        RV40kalignList.append(line)
    elif IDname in RV40ListIDs and aligner == "maaft":
        RV40maaftList.append(line)
    elif IDname in RV40ListIDs and aligner == "muscle":
        RV40muscleList.append(line)
    elif IDname in RV50ListIDs and aligner == "omega":
        RV50omegaList.append(line)
    elif IDname in RV50ListIDs and aligner == "kalign":
        RV50kalignList.append(line)
    elif IDname in RV50ListIDs and aligner == "maaft":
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

averageRV11Omega = averageSeconds(RV11omegaList)
averageRV11Muscle = averageSeconds(RV11muscleList)
averageRV11Maaft = averageSeconds(RV11maaftList)
averageRV11Kalign = averageSeconds(RV11kalignList)

averageRV12Omega = averageSeconds(RV12omegaList)
averageRV12Muscle = averageSeconds(RV12muscleList)
averageRV12Maaft = averageSeconds(RV12maaftList)
averageRV12Kalign = averageSeconds(RV12kalignList)

averageRV20Omega = averageSeconds(RV20omegaList)
averageRV20Muscle = averageSeconds(RV20muscleList)
averageRV20Maaft = averageSeconds(RV20maaftList)
averageRV20Kalign = averageSeconds(RV20kalignList)

averageRV30Omega = averageSeconds(RV30omegaList)
averageRV30Muscle = averageSeconds(RV30muscleList)
averageRV30Maaft = averageSeconds(RV30maaftList)
averageRV30Kalign = averageSeconds(RV30kalignList)

averageRV40Omega = averageSeconds(RV40omegaList)
averageRV40Muscle = averageSeconds(RV40muscleList)
averageRV40Maaft = averageSeconds(RV40maaftList)
averageRV40Kalign = averageSeconds(RV40kalignList)

averageRV50Omega = averageSeconds(RV50omegaList)
averageRV50Muscle = averageSeconds(RV50muscleList)
averageRV50Maaft = averageSeconds(RV50maaftList)
averageRV50Kalign = averageSeconds(RV50kalignList)

