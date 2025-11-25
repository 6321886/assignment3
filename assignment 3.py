import csv                                   # import csv module for CSV read/write
import matplotlib.pyplot as plt              # import matplotlib for plotting
import numpy as np                            # import NumPy for arrays



# Function 1: File I/O - Writing and Reading from a Text File
# Writes a list of numbers to a file and then reads them back as a list of integers.

def write_and_read_txt(filename, numbers):

    with open(filename, "w") as f:            # open file for writing
        for num in numbers:                   # loop through numbers
            f.write(str(num) + "\n")         # write number with newline

    result = []                               # create empty list to store read numbers
    with open(filename, "r") as f:            # open file for reading
        for line in f:                        # loop through each line
            result.append(int(line.strip()))  # convert line to int and add to list
    return result                             # return list of integers




## Function 2: File I/O - Writing and Reading from a CSV File
# Writes a list of lists to a CSV file and reads it back.

def write_and_read_csv(filename, data):
    
    with open(filename, "w", newline="") as f:        # open CSV file for writing
        writer = csv.writer(f)                        # create CSV writer
        writer.writerows(data)                        # write all rows to file

    result = []                                      # create list to store read rows
    with open(filename, "r") as f:                   # open CSV file for reading
        reader = csv.reader(f)                       # create CSV reader
        for row in reader:                           # loop through each row
            result.append(row)                       # add row to result list
    return result                                    # return list of lists



# Function 3: Reading an Array from a File
# Reads a space-separated array from a text file and converts it to a NumPy array.

def read_array_from_file(filename):

    with open(filename, "r") as f:                   # open file for reading
        content = f.read().strip()                   # read file and remove whitespace

    if content == "":                                # if file is empty
        return np.array([])                          # return empty NumPy array

    arr = list(map(float, content.split()))          # split by spaces, convert to float
    return np.array(arr)                              # return as NumPy array



# Function 4: Plotting Data with plot() and show()
# This function plots a given list of numbers as a line graph.

def plot_data(numbers):

    plt.plot(numbers, color='pink')                                # create line plot
    plt.title("Line Plot of Data")                   # set title
    plt.xlabel("Index")                              # x-axis label
    plt.ylabel("Value")                              # y-axis label
    plt.show()                                       # display plot



# Function 5: Density Plot
# This function takes a list of numbers and plots a density plot.

def density_plot(data):

    plt.hist(data, bins=20, color='pink', density=True)           # histogram as density plot
    plt.title("Density Plot")                        # set title
    plt.xlabel("Value")                              # x-axis label
    plt.ylabel("Density")                            # y-axis label
    plt.show()                                       # display plot




# EXAMPLE TEST CALLS


print("Testing TXT function:", write_and_read_txt("numbers.txt", [1, 2, 3, 4, 5]))           # test Q1


print("Testing CSV function:", write_and_read_csv("data.csv", [["a", 1], ["b", 2], ["c", 3]])) # test Q2


with open("array.txt", "w") as f:                       # create file for Q3 test
    f.write("1.5 2.5 3.5 4.5")                          # write space-separated numbers
print("ARRAY TEST:", read_array_from_file("array.txt"))  # test Q3


plot_data([1, 4, 9, 16, 25])                             # test Q4: line plot


density_plot([1, 2, 2, 3, 3, 3, 4, 4, 5])               # test Q5: density plot
