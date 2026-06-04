Instructions to run the python codes for Fig. 4. It generates the figure, but it also calculates adjusted d13c_CW to d13c_DIC, generates tables with statistics on the model-data comparison, and generates model-data scatter plots as discussed in the paper. 

Download the file d13c_model_data_sites.zip from http://hdl.handle.net/11336/267413 and extract it. Folders for each simulation will appear, with position, age, d13c data and d13 model outputs. Run the python script in the parent directory of those folders. 


The libraries needed are 

pandas
glob
os
math
numpy
scipy.signal
matplotlib.pyplot

