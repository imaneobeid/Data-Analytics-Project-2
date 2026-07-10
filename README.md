# Data Analytics Project 2 - Exploratory Data Analysis

About the Project
This project is about exploring our cleaned dataset from Project 1 to find hidden patterns, trends, and unusual data points (outliers). 
Instead of just looking at raw numbers, we look at how the data is distributed to find out what stories or insights it can tell us.

 What the Code Does:

1. **Loads the Data:** Reads the clean data file from Project 1.
2. **Five-Number Summary:** Automatically calculates basic numbers like the Minimum, Maximum, Median, and Quartiles to see the data range.
3. **Checks Data Distribution:** Checks if columns are symmetrical (balanced) or skewed (unbalanced). 
   * If balanced, the code tells you to look at the **Mean**.
   * If skewed (has weird extremes), it tells you to look at the **Median**.
4. **Finds Outliers:** Identifies extreme values that don't match the rest of the data.
5. **Saves Graphs:** Automatically creates and saves a picture/plot for each number column showing where the data bundles up.

