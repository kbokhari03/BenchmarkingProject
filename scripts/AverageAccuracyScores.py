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





#initialize lists for each id and aligner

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

#Add ids to each category
RV11ListIDs = ["BALBS" + "0" + str(element) for element in range(10,40)]
for element in range(2,10):
    RV11ListIDs.append("BALBS" + "0" + str(element))
RV12ListIDs = ["BALBS" + "0" + str(element) for element in range(40,84)]
RV20ListIDs = ["BALBS" + "0" + str(element) for element in range(84,100)]
for element in range(100,125):
    RV20ListIDs.append("BALBS" + str(element))
RV30ListIDs = ["BALBS" + str(element) for element in range(125,155)]
RV40ListIDs = ["BALBS" + str(element) for element in range(155,204)]
RV50ListIDs = ["BALBS" + str(element) for element in range(204,220)]

#sort ID and aligner based on input file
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

#Function to calculate accuracy score average
def averageColumnScorePSScore(list):
    columnScoreList = [] #initialize empty list
    sumOfPairsList = [] #initalize empty list
    for line in list: #iterate through lines
        ColumnScore = float(line.rstrip("\n").split("\t")[3]) #grab column score
        sumOfPairs = float(line.rstrip("\n").split("\t")[2]) #grab sum of pairs score
        columnScoreList.append(ColumnScore) #add to list
        sumOfPairsList.append(sumOfPairs) #add to list
    #return averages using mean stat function
    return str(round(statistics.mean(sumOfPairsList),3)) + "\t" + str(round(statistics.mean(columnScoreList),3))

#calculate averages for each catergory and aligner
averageRV11Omega = averageColumnScorePSScore(RV11omegaList)
averageRV11Muscle = averageColumnScorePSScore(RV11muscleList)
averageRV11Maaft = averageColumnScorePSScore(RV11maaftList)
averageRV11Kalign = averageColumnScorePSScore(RV11kalignList)

averageRV12Omega = averageColumnScorePSScore(RV12omegaList)
averageRV12Muscle = averageColumnScorePSScore(RV12muscleList)
averageRV12Maaft = averageColumnScorePSScore(RV12maaftList)
averageRV12Kalign = averageColumnScorePSScore(RV12kalignList)

averageRV20Omega = averageColumnScorePSScore(RV20omegaList)
averageRV20Muscle = averageColumnScorePSScore(RV20muscleList)
averageRV20Maaft = averageColumnScorePSScore(RV20maaftList)
averageRV20Kalign = averageColumnScorePSScore(RV20kalignList)

averageRV30Omega = averageColumnScorePSScore(RV30omegaList)
averageRV30Muscle = averageColumnScorePSScore(RV30muscleList)
averageRV30Maaft = averageColumnScorePSScore(RV30maaftList)
averageRV30Kalign = averageColumnScorePSScore(RV30kalignList)

averageRV40Omega = averageColumnScorePSScore(RV40omegaList)
averageRV40Muscle = averageColumnScorePSScore(RV40muscleList)
averageRV40Maaft = averageColumnScorePSScore(RV40maaftList)
averageRV40Kalign = averageColumnScorePSScore(RV40kalignList)

averageRV50Omega = averageColumnScorePSScore(RV50omegaList)
averageRV50Muscle = averageColumnScorePSScore(RV50muscleList)
averageRV50Maaft = averageColumnScorePSScore(RV50maaftList)
averageRV50Kalign = averageColumnScorePSScore(RV50kalignList)



#write final scores with  ID and scores and catergory
with open(outfile, "w") as f:
    f.write("Type of Alignment" + "\t" + "Aligner" + "\t" + "Sum Of Pairs Score" + "\t" + "Column Score" + "\n")
    f.write( "<20 percent identity" + "\t" + "clustalOmega" +"\t" + str(averageRV11Omega) + "\n")
    f.write( "<20 percent identity" + "\t" + "muscle" +"\t" + str(averageRV11Muscle) + "\n")
    f.write( "<20 percent identity" + "\t" + "maaft" +"\t" + str(averageRV11Maaft) + "\n")
    f.write( "<20 percent identity" + "\t" + "Kalign" +"\t" + str(averageRV11Kalign) + "\n")
    f.write( ">20 percent identity" + "\t" + "clustalOmega" + "\t" +str(averageRV12Omega) + "\n")
    f.write( ">20 percent identity" + "\t" + "muscle" + "\t" +str(averageRV12Muscle) + "\n")
    f.write( ">20 percent identity" + "\t" + "maaft" + "\t" +str(averageRV12Maaft) + "\n")
    f.write( ">20 percent identity" + "\t" + "Kalign" + "\t" +str(averageRV12Kalign) + "\n")
    f.write( "Highly Diverged Orphan Seq." + "\t" + "clustalOmega" + "\t" + str(averageRV20Omega) + "\n")
    f.write( "Highly Diverged Orphan Seq." + "\t" + "muscle" + "\t" +  str(averageRV20Muscle) + "\n")
    f.write( "Highly Diverged Orphan Seq." + "\t" + "maaft" + "\t" + str(averageRV20Maaft) + "\n")
    f.write( "Highly Diverged Orphan Seq." + "\t" + "Kalign" + "\t" + str(averageRV20Kalign) + "\n")
    f.write( "Subgroups with <20 percent" + "\t" + "clustalOmega" + "\t" + str(averageRV30Omega) + "\n")
    f.write( "Subgroups with <20 percent" + "\t" + "muscle" + "\t" + str(averageRV30Muscle) + "\n")
    f.write( "Subgroups with <20 percent" + "\t" + "maaft" + "\t" + str(averageRV30Maaft) + "\n")
    f.write( "Subgroups with <20 percent" + "\t" + "Kalign" + "\t" + str(averageRV30Kalign) + "\n")
    f.write( "Sequences with N-C terminal extensions" + "\t" + "clustalOmega" + "\t" + str(averageRV40Omega) + "\n")
    f.write( "Sequences with N-C terminal extensions" + "\t" + "muscle" + "\t" + str(averageRV40Muscle) + "\n")
    f.write( "Sequences with N-C terminal extensions" + "\t" + "maaft" + "\t" + str(averageRV40Maaft) + "\n")
    f.write( "Sequences with N-C terminal extensions" + "\t" + "Kalign" + "\t" + str(averageRV40Kalign) + "\n")
    f.write( "Internal Insertions" + "\t" + "clustalOmega" + "\t" + str(averageRV50Omega) + "\n")
    f.write( "Internal Insertions" + "\t" + "muscle" + "\t" + str(averageRV50Muscle) + "\n")
    f.write( "Internal Insertions" + "\t" + "maaft" + "\t" + str(averageRV50Maaft) + "\n")
    f.write( "Internal Insertions" + "\t" + "Kalign" + "\t" + str(averageRV50Kalign) + "\n")

   
