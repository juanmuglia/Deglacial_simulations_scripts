import pandas as pd
import glob
import os
import math
import numpy as np
import matplotlib.pyplot as plt
import csv


y1,y2 = 14000,19000



colors=['blue','midnightblue','cyan','blueviolet','lime','darkgreen','red']
colors=['tomato','firebrick','cyan','blueviolet','lime','darkgreen','orange']
colors=['#377eb8', '#ff7f00', '#4daf4a','#f781bf', '#a65628', '#984ea3','#999999', '#e41a1c', '#dede00']





lineresults=[('corr','rmse','slope','origin','sddatasdmodeldiff','rsq')]
lineresults = pd.DataFrame(lineresults)
lineresults.to_csv('resultsglobal.csv',header=False,index=False)
lineresults.to_csv('resultsnatl.csv',header=False,index=False)
lineresults.to_csv('resultssatl.csv',header=False,index=False)
lineresults.to_csv('resultsindopac.csv',header=False,index=False)
lineresults.to_csv('resultsso.csv',header=False,index=False)




modelpath00 = 'Control'
modelpath0 = modelpath00 + "/"
modelpath01 = 'LDust'
modelpath1 = modelpath01 + "/"
modelpath02 = 'SOWind'
modelpath2 = modelpath02 + "/"
modelpath03 = 'SOWind_LDust' 
modelpath3 = modelpath03 + "/"
modelpath04 = 'LFWF'
modelpath4 = modelpath04 + "/"
modelpath05 = 'HFWF'
modelpath5 = modelpath05 + "/"
modelpath06 = 'LFWF_SOWind_LDust'
modelpath6 = modelpath06 + "/"
modelpath07 = 'HFWF_SOWind_LDust'
modelpath7 = modelpath07 + "/"


modelpath = glob.glob(modelpath0 + "*.csv")
model_list = []
for file in modelpath:
    name = file.split(str(modelpath))[-1]
    name = name.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    taxondata = taxondata[taxondata['d13cmodel']>-5.]
    olddata = taxondata[taxondata["age"] > y1]
    mydata = olddata[olddata["age"] < y2]
    metadata = pd.concat([mydata["ocean"],mydata["taxon"],mydata["lon"],mydata["lat"],mydata["depth"]],axis=1).reset_index(drop=True)
    model = mydata
    model['ageshift'] = model['age']    
    if (len(model['d13cmodel'])>5.):
     if (min(model['d13cmodel'])>-5.):
      model['d13cadjust'] = model['d13cmodel']*0.74+0.19
      model_list.append(model)
modelappended = pd.concat(model_list, ignore_index=True)
modelappended.to_csv('figalldatamodel0.csv')
 

 



modelpath = glob.glob(modelpath1 + "*.csv")
model_list = []
for file in modelpath:
    name = file.split(str(modelpath0))[-1]
    name = name.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    taxondata = taxondata[taxondata['d13cmodel']>-5.]
    olddata = taxondata[taxondata["age"] > y1]
    mydata = olddata[olddata["age"] < y2]
    metadata = pd.concat([mydata["ocean"],mydata["taxon"],mydata["lon"],mydata["lat"],mydata["depth"]],axis=1).reset_index(drop=True)
    model = mydata
    model['ageshift'] = model['age']    
    if (len(model['d13cmodel'])>5.):
     if (min(model['d13cmodel'])>-5.):
      model['d13cadjust'] = model['d13cmodel']*0.74+0.19
      model_list.append(model)
modelappended = pd.concat(model_list, ignore_index=True)
modelappended.to_csv('figalldatamodel1.csv')
 
 
 
 
 


modelpath = glob.glob(modelpath2 + "*.csv")
model_list = []
for file in modelpath:
    name = file.split(str(modelpath0))[-1]
    name = name.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    taxondata = taxondata[taxondata['d13cmodel']>-5.]
    olddata = taxondata[taxondata["age"] > y1]
    mydata = olddata[olddata["age"] < y2]
    metadata = pd.concat([mydata["ocean"],mydata["taxon"],mydata["lon"],mydata["lat"],mydata["depth"]],axis=1).reset_index(drop=True)
    model = mydata
    model['ageshift'] = model['age']    
    if (len(model['d13cmodel'])>5.):
     if (min(model['d13cmodel'])>-5.):
      model['d13cadjust'] = model['d13cmodel']*0.74+0.19
      model_list.append(model)
modelappended = pd.concat(model_list, ignore_index=True)
modelappended.to_csv('figalldatamodel2.csv')
 
 

 


modelpath = glob.glob(modelpath3 + "*.csv")
model_list = []
for file in modelpath:
    name = file.split(str(modelpath0))[-1]
    name = name.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    taxondata = taxondata[taxondata['d13cmodel']>-5.]
    olddata = taxondata[taxondata["age"] > y1]
    mydata = olddata[olddata["age"] < y2]
    metadata = pd.concat([mydata["ocean"],mydata["taxon"],mydata["lon"],mydata["lat"],mydata["depth"]],axis=1).reset_index(drop=True)
    model = mydata
    model['ageshift'] = model['age']    
    if (len(model['d13cmodel'])>5.):
     if (min(model['d13cmodel'])>-5.):
      model['d13cadjust'] = model['d13cmodel']*0.74+0.19
      model_list.append(model)
modelappended = pd.concat(model_list, ignore_index=True)
modelappended.to_csv('figalldatamodel3.csv')
 
 
 
 


modelpath = glob.glob(modelpath4 + "*.csv")
model_list = []
for file in modelpath:
    name = file.split(str(modelpath0))[-1]
    name = name.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    taxondata = taxondata[taxondata['d13cmodel']>-5.]
    olddata = taxondata[taxondata["age"] > y1]
    mydata = olddata[olddata["age"] < y2]
    metadata = pd.concat([mydata["ocean"],mydata["taxon"],mydata["lon"],mydata["lat"],mydata["depth"]],axis=1).reset_index(drop=True)
    model = mydata
    model['ageshift'] = model['age']    
    if (len(model['d13cmodel'])>5.):
     if (min(model['d13cmodel'])>-5.):
      model['d13cadjust'] = model['d13cmodel']*0.74+0.19
      model_list.append(model)
modelappended = pd.concat(model_list, ignore_index=True)
modelappended.to_csv('figalldatamodel4.csv')
 





modelpath = glob.glob(modelpath5 + "*.csv")
model_list = []
for file in modelpath:
    name = file.split(str(modelpath0))[-1]
    name = name.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    taxondata = taxondata[taxondata['d13cmodel']>-5.]
    olddata = taxondata[taxondata["age"] > y1]
    mydata = olddata[olddata["age"] < y2]
    metadata = pd.concat([mydata["ocean"],mydata["taxon"],mydata["lon"],mydata["lat"],mydata["depth"]],axis=1).reset_index(drop=True)
    model = mydata
    model['ageshift'] = model['age']    
    if (len(model['d13cmodel'])>5.):
     if (min(model['d13cmodel'])>-5.):
      model['d13cadjust'] = model['d13cmodel']*0.74+0.19
      model_list.append(model)
modelappended = pd.concat(model_list, ignore_index=True)
modelappended.to_csv('figalldatamodel5.csv')
 
 
 
 


modelpath = glob.glob(modelpath6 + "*.csv")
model_list = []
for file in modelpath:
    name = file.split(str(modelpath0))[-1]
    name = name.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    taxondata = taxondata[taxondata['d13cmodel']>-5.]
    olddata = taxondata[taxondata["age"] > y1]
    mydata = olddata[olddata["age"] < y2]
    metadata = pd.concat([mydata["ocean"],mydata["taxon"],mydata["lon"],mydata["lat"],mydata["depth"]],axis=1).reset_index(drop=True)
    model = mydata
    model['ageshift'] = model['age']    
    if (len(model['d13cmodel'])>5.):
     if (min(model['d13cmodel'])>-5.):
      model['d13cadjust'] = model['d13cmodel']*0.74+0.19
      model_list.append(model)
modelappended = pd.concat(model_list, ignore_index=True)
modelappended.to_csv('figalldatamodel6.csv')
 




modelpath = glob.glob(modelpath7 + "*.csv")
model_list = []
for file in modelpath:
    name = file.split(str(modelpath0))[-1]
    name = name.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    taxondata = taxondata[taxondata['d13cmodel']>-5.]
    olddata = taxondata[taxondata["age"] > y1]
    mydata = olddata[olddata["age"] < y2]
    metadata = pd.concat([mydata["ocean"],mydata["taxon"],mydata["lon"],mydata["lat"],mydata["depth"]],axis=1).reset_index(drop=True)
    model = mydata
    model['ageshift'] = model['age']    
    if (len(model['d13cmodel'])>5.):
     if (min(model['d13cmodel'])>-5.):
      model['d13cadjust'] = model['d13cmodel']*0.74+0.19
      model_list.append(model)
modelappended = pd.concat(model_list, ignore_index=True)
modelappended.to_csv('figalldatamodel7.csv')
 




output = pd.read_csv('figalldatamodel0.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsglobal.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel1.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsglobal.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel2.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsglobal.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel3.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsglobal.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel4.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']#+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsglobal.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel5.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsglobal.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel6.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsglobal.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel7.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsglobal.csv',mode='a',header=False,index=False)  





output = pd.read_csv('figalldatamodel0.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']>0.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsnatl.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel1.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']>0.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsnatl.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel2.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']>0.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsnatl.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel3.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']>0.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsnatl.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel4.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']>0.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsnatl.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel5.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']>0.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsnatl.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel6.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']>0.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsnatl.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel7.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']>0.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsnatl.csv',mode='a',header=False,index=False)  





output = pd.read_csv('figalldatamodel0.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']<0.)&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultssatl.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel1.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']<0.)&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultssatl.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel2.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']<0.)&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultssatl.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel3.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']<0.)&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultssatl.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel4.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']<0.)&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultssatl.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel5.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']<0.)&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultssatl.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel6.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']<0.)&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultssatl.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel7.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['ocean']==1.)&(output['lat']<0.)&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultssatl.csv',mode='a',header=False,index=False)  







output = pd.read_csv('figalldatamodel0.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[((output['ocean']==2.)|(output['ocean']==3.))&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsindopac.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel1.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[((output['ocean']==2.)|(output['ocean']==3.))&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsindopac.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel2.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[((output['ocean']==2.)|(output['ocean']==3.))&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsindopac.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel3.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[((output['ocean']==2.)|(output['ocean']==3.))&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsindopac.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel4.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[((output['ocean']==2.)|(output['ocean']==3.))&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsindopac.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel5.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[((output['ocean']==2.)|(output['ocean']==3.))&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsindopac.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel6.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[((output['ocean']==2.)|(output['ocean']==3.))&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsindopac.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel7.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[((output['ocean']==2.)|(output['ocean']==3.))&(output['lat']>-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsindopac.csv',mode='a',header=False,index=False)  

















output = pd.read_csv('figalldatamodel0.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['lat']<-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsso.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel1.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['lat']<-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsso.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel2.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['lat']<-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsso.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel3.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['lat']<-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsso.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel4.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['lat']<-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsso.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel5.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['lat']<-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsso.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel6.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['lat']<-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsso.csv',mode='a',header=False,index=False)  
output = pd.read_csv('figalldatamodel7.csv', index_col=False)
output = output[output['taxon']==1.]
output = output[(output['lat']<-35.)]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
slope = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[0]
origin = np.polyfit(output['d13cadjust'], output['d13cdata'], 1)[1] 
corr = output['d13cadjust'].corr(output['d13cdata'])
sdmodel = output['d13cadjust'].std()
sddata = output['d13cdata'].std() 
rmse = abs(math.sqrt(np.square(np.subtract(output['d13cadjust'],output['d13cdata'])).mean()))/0.54
mean_y = np.mean(output['d13cdata'])
mean_x = np.mean(output['d13cadjust'])
var_y = np.var(output['d13cdata'])
var_x = np.var(output['d13cadjust'])
cov_xy = np.cov(output['d13cdata'], output['d13cadjust'])[0, 1]
ccc = (2*cov_xy)/(var_x+var_y+(mean_x-mean_y)**2)
rsq=ccc
line=pd.DataFrame([(corr,rmse,slope,origin,abs(sddata-sdmodel)/0.54,rsq)])
line.to_csv('resultsso.csv',mode='a',header=False,index=False)  



results = pd.read_csv('resultsglobal.csv', index_col=False)


####################################global

fig, ax = plt.subplots(4, 2)
plt.subplots_adjust(wspace=0.08,hspace=0.13)  
fig.suptitle('Global',fontsize=16)

output = pd.read_csv('figalldatamodel0.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[0, 0].set_ylim(-1,2)
ax[0, 0].set_xlim(-1,2)
ax[0, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[0, 0].yaxis.set_ticks_position("left")
ax[0, 0].yaxis.set_label_position("left")
ax[0, 0].set_xticklabels([])

outputna = output
ax[0, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][0]*x+results['origin'][0]#/results['slope'][0]
ax[0, 0].plot(x, y, 'b-',linewidth=1)
ax[0, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[0, 0].text(-0.8, 1.6, 'Control', fontsize=8)
ax[0, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][0],2)), fontsize=8)


output = pd.read_csv('figalldatamodel1.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[0, 1].set_ylim(-1,2)
ax[0, 1].set_xlim(-1,2)
ax[0, 1].yaxis.set_ticks_position("right")
ax[0, 1].yaxis.set_label_position("right")
ax[0, 1].set_xticklabels([])

outputna = output
ax[0, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][1]*x+results['origin'][1]
ax[0, 1].plot(x, y, 'b-',linewidth=1)
ax[0, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[0, 1].text(-0.8, 1.6, 'LDust', fontsize=8)
ax[0, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][1],2)), fontsize=8)


output = pd.read_csv('figalldatamodel2.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[1, 0].set_ylim(-1,2)
ax[1, 0].set_xlim(-1,2)
ax[1, 0].yaxis.set_ticks_position("left")
ax[1, 0].yaxis.set_label_position("left")
ax[1, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[1, 0].set_xticklabels([])

outputna = output
ax[1, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][2]*x+results['origin'][2]
ax[1, 0].plot(x, y, 'b-',linewidth=1)
ax[1, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[1, 0].text(-0.8, 1.6, 'SOWind', fontsize=8)
ax[1, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][2],2)), fontsize=8)

output = pd.read_csv('figalldatamodel3.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[1, 1].set_ylim(-1,2)
ax[1, 1].set_xlim(-1,2)
ax[1, 1].yaxis.set_ticks_position("right")
ax[1, 1].yaxis.set_label_position("right")
ax[1, 1].set_xticklabels([])

outputna = output
ax[1, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][3]*x+results['origin'][3]
ax[1, 1].plot(x, y, 'b-',linewidth=1)
ax[1, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[1, 1].text(-0.8, 1.6, 'SOWind_LDust', fontsize=8)
ax[1, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][3],2)), fontsize=8)

output = pd.read_csv('figalldatamodel4.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[2, 0].set_ylim(-1,2)
ax[2, 0].set_xlim(-1,2)
ax[2, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[2, 0].yaxis.set_ticks_position("left")
ax[2, 0].yaxis.set_label_position("left")
ax[2, 0].set_xticklabels([])

outputna = output
ax[2, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][4]*x+results['origin'][4]
ax[2, 0].plot(x, y, 'b-',linewidth=1)
ax[2, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[2, 0].text(-0.8, 1.6, 'LFWF', fontsize=8)
ax[2, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][4],2)), fontsize=8)

output = pd.read_csv('figalldatamodel5.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[2, 1].set_ylim(-1,2)
ax[2, 1].set_xlim(-1,2)
ax[2, 1].yaxis.set_ticks_position("right")
ax[2, 1].yaxis.set_label_position("right")
ax[2, 1].set_xticklabels([])


outputna = output
ax[2, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][5]*x+results['origin'][5]
ax[2, 1].plot(x, y, 'b-',linewidth=1)
ax[2, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[2, 1].text(-0.8, 1.6, 'HFWF', fontsize=8)
ax[2, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][5],2)), fontsize=8)







output = pd.read_csv('figalldatamodel6.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[3, 0].set_ylim(-1,2)
ax[3, 0].set_xlim(-1,2)
ax[3, 0].set_xlabel('Model $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 0].yaxis.set_ticks_position("left")
ax[3, 0].yaxis.set_label_position("left")

outputna = output
ax[3, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][6]*x+results['origin'][0]
ax[3, 0].plot(x, y, 'b-',linewidth=1)
ax[3, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[3, 0].text(-0.8, 1.6, 'LFWF_SOWind_LDust', fontsize=8)
ax[3, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][6],2)), fontsize=8)

output = pd.read_csv('figalldatamodel7.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[3, 1].set_ylim(-1,2)
ax[3, 1].set_xlim(-1,2)
ax[3, 1].set_xlabel('Model $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 1].yaxis.set_ticks_position("right")
ax[3, 1].yaxis.set_label_position("right")


outputna = output
ax[3, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][7]*x+results['origin'][1]
ax[3, 1].plot(x, y, 'b-',linewidth=1)
ax[3, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[3, 1].text(-0.8, 1.6, 'HFWF_SOWind_LDust', fontsize=8)
ax[3, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][7],2)), fontsize=8)

plt.savefig('scatterplot-global.pdf', format='pdf', dpi=5000)







results = pd.read_csv('resultsnatl.csv', index_col=False)


####################################natl


fig, ax = plt.subplots(4, 2)
plt.subplots_adjust(wspace=0.08,hspace=0.13)  
fig.suptitle('North Atlantic',fontsize=16)

output = pd.read_csv('figalldatamodel0.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[0, 0].set_ylim(-1,2)
ax[0, 0].set_xlim(-1,2)
ax[0, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[0, 0].yaxis.set_ticks_position("left")
ax[0, 0].yaxis.set_label_position("left")
ax[0, 0].set_xticklabels([])

outputna = output[(output['ocean'] == 1.) & (output['lat']>0.)]
ax[0, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][0]*x+results['origin'][0]
ax[0, 0].plot(x, y, 'b-',linewidth=1)
ax[0, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[0, 0].text(-0.8, 1.6, 'Control', fontsize=8)
ax[0, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][0],2)), fontsize=8)


output = pd.read_csv('figalldatamodel1.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[0, 1].set_ylim(-1,2)
ax[0, 1].set_xlim(-1,2)
ax[0, 1].yaxis.set_ticks_position("right")
ax[0, 1].yaxis.set_label_position("right")
ax[0, 1].set_xticklabels([])

outputna = output[(output['ocean'] == 1.) & (output['lat']>0.)]
ax[0, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][1]*x+results['origin'][1]
ax[0, 1].plot(x, y, 'b-',linewidth=1)
ax[0, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[0, 1].text(-0.8, 1.6, 'LDust', fontsize=8)
ax[0, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][1],2)), fontsize=8)

output = pd.read_csv('figalldatamodel2.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[1, 0].set_ylim(-1,2)
ax[1, 0].set_xlim(-1,2)
ax[1, 0].yaxis.set_ticks_position("left")
ax[1, 0].yaxis.set_label_position("left")
ax[1, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[1, 0].set_xticklabels([])

outputna = output[(output['ocean'] == 1.) & (output['lat']>0.)]
ax[1, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][2]*x+results['origin'][2]
ax[1, 0].plot(x, y, 'b-',linewidth=1)
ax[1, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[1, 0].text(-0.8, 1.6, 'SOWind', fontsize=8)
ax[1, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][2],2)), fontsize=8)

output = pd.read_csv('figalldatamodel3.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[1, 1].set_ylim(-1,2)
ax[1, 1].set_xlim(-1,2)
ax[1, 1].yaxis.set_ticks_position("right")
ax[1, 1].yaxis.set_label_position("right")
ax[1, 1].set_xticklabels([])

outputna = output[(output['ocean'] == 1.) & (output['lat']>0.)]
ax[1, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][3]*x+results['origin'][3]
ax[1, 1].plot(x, y, 'b-',linewidth=1)
ax[1, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[1, 1].text(-0.8, 1.6, 'SOWind_LDust', fontsize=8)
ax[1, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][3],2)), fontsize=8)

output = pd.read_csv('figalldatamodel4.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[2, 0].set_ylim(-1,2)
ax[2, 0].set_xlim(-1,2)
ax[2, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[2, 0].yaxis.set_ticks_position("left")
ax[2, 0].yaxis.set_label_position("left")
ax[2, 0].set_xticklabels([])

outputna = output[(output['ocean'] == 1.) & (output['lat']>0.)]
ax[2, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][4]*x+results['origin'][4]
ax[2, 0].plot(x, y, 'b-',linewidth=1)
ax[2, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[2, 0].text(-0.8, 1.6, 'LFWF', fontsize=8)
ax[2, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][4],2)), fontsize=8)

output = pd.read_csv('figalldatamodel5.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[2, 1].set_ylim(-1,2)
ax[2, 1].set_xlim(-1,2)
ax[2, 1].yaxis.set_ticks_position("right")
ax[2, 1].yaxis.set_label_position("right")
ax[2, 1].set_xticklabels([])


outputna = output[(output['ocean'] == 1.) & (output['lat']>0.)]
ax[2, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][5]*x+results['origin'][5]
ax[2, 1].plot(x, y, 'b-',linewidth=1)
ax[2, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[2, 1].text(-0.8, 1.6, 'HFWF', fontsize=8)
ax[2, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][5],2)), fontsize=8)







output = pd.read_csv('figalldatamodel6.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[3, 0].set_ylim(-1,2)
ax[3, 0].set_xlim(-1,2)
ax[3, 0].set_xlabel('Model $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 0].yaxis.set_ticks_position("left")
ax[3, 0].yaxis.set_label_position("left")

outputna = output[(output['ocean'] == 1.) & (output['lat']>0.)]
ax[3, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][6]*x+results['origin'][6]
ax[3, 0].plot(x, y, 'b-',linewidth=1)
ax[3, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[3, 0].text(-0.8, 1.6, 'LFWF_SOWind_LDust', fontsize=8)
ax[3, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][6],2)), fontsize=8)

output = pd.read_csv('figalldatamodel7.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[3, 1].set_ylim(-1,2)
ax[3, 1].set_xlim(-1,2)
ax[3, 1].set_xlabel('Model $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 1].yaxis.set_ticks_position("right")
ax[3, 1].yaxis.set_label_position("right")


outputna = output[(output['ocean'] == 1.) & (output['lat']>0.)]
ax[3, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][7]*x+results['origin'][7]
ax[3, 1].plot(x, y, 'b-',linewidth=1)
ax[3, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[3, 1].text(-0.8, 1.6, 'HFWF_SOWind_LDust', fontsize=8)
ax[3, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][7],2)), fontsize=8)

plt.savefig('scatterplot-natl.pdf', format='pdf', dpi=5000)















results = pd.read_csv('resultssatl.csv', index_col=False)


####################################satl


fig, ax = plt.subplots(4, 2)
plt.subplots_adjust(wspace=0.08,hspace=0.13)  
fig.suptitle('South Atlantic',fontsize=16)

output = pd.read_csv('figalldatamodel0.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[0, 0].set_ylim(-1,2)
ax[0, 0].set_xlim(-1,2)
ax[0, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[0, 0].yaxis.set_ticks_position("left")
ax[0, 0].yaxis.set_label_position("left")
ax[0, 0].set_xticklabels([])

outputna = output[(output['ocean'] == 1.) & (output['lat'] > -35.) & (output['lat'] < 0.)]
ax[0, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][0]*x+results['origin'][0]
ax[0, 0].plot(x, y, 'b-',linewidth=1)
ax[0, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[0, 0].text(-0.8, 1.6, 'Control', fontsize=8)
ax[0, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][0],2)), fontsize=8)


output = pd.read_csv('figalldatamodel1.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[0, 1].set_ylim(-1,2)
ax[0, 1].set_xlim(-1,2)
ax[0, 1].yaxis.set_ticks_position("right")
ax[0, 1].yaxis.set_label_position("right")
ax[0, 1].set_xticklabels([])

outputna = output[(output['ocean'] == 1.) & (output['lat'] > -35.) & (output['lat'] < 0.)]
ax[0, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][1]*x+results['origin'][1]
ax[0, 1].plot(x, y, 'b-',linewidth=1)
ax[0, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[0, 1].text(-0.8, 1.6, 'LDust', fontsize=8)
ax[0, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][1],2)), fontsize=8)

output = pd.read_csv('figalldatamodel2.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[1, 0].set_ylim(-1,2)
ax[1, 0].set_xlim(-1,2)
ax[1, 0].yaxis.set_ticks_position("left")
ax[1, 0].yaxis.set_label_position("left")
ax[1, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[1, 0].set_xticklabels([])

outputna = output[(output['ocean'] == 1.) & (output['lat'] > -35.) & (output['lat'] < 0.)]
ax[1, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][2]*x+results['origin'][2]
ax[1, 0].plot(x, y, 'b-',linewidth=1)
ax[1, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[1, 0].text(-0.8, 1.6, 'SOWind', fontsize=8)
ax[1, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][2],2)), fontsize=8)

output = pd.read_csv('figalldatamodel3.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[1, 1].set_ylim(-1,2)
ax[1, 1].set_xlim(-1,2)
ax[1, 1].yaxis.set_ticks_position("right")
ax[1, 1].yaxis.set_label_position("right")
ax[1, 1].set_xticklabels([])

outputna = output[(output['ocean'] == 1.) & (output['lat'] > -35.) & (output['lat'] < 0.)]
ax[1, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][3]*x+results['origin'][3]
ax[1, 1].plot(x, y, 'b-',linewidth=1)
ax[1, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[1, 1].text(-0.8, 1.6, 'SOWind_LDust', fontsize=8)
ax[1, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][3],2)), fontsize=8)

output = pd.read_csv('figalldatamodel4.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[2, 0].set_ylim(-1,2)
ax[2, 0].set_xlim(-1,2)
ax[2, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[2, 0].yaxis.set_ticks_position("left")
ax[2, 0].yaxis.set_label_position("left")
ax[2, 0].set_xticklabels([])

outputna = output[(output['ocean'] == 1.) & (output['lat'] > -35.) & (output['lat'] < 0.)]
ax[2, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][4]*x+results['origin'][4]
ax[2, 0].plot(x, y, 'b-',linewidth=1)
ax[2, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[2, 0].text(-0.8, 1.6, 'LFWF', fontsize=8)
ax[2, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][4],2)), fontsize=8)

output = pd.read_csv('figalldatamodel5.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[2, 1].set_ylim(-1,2)
ax[2, 1].set_xlim(-1,2)
ax[2, 1].yaxis.set_ticks_position("right")
ax[2, 1].yaxis.set_label_position("right")
ax[2, 1].set_xticklabels([])


outputna = output[(output['ocean'] == 1.) & (output['lat'] > -35.) & (output['lat'] < 0.)]
ax[2, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][5]*x+results['origin'][5]
ax[2, 1].plot(x, y, 'b-',linewidth=1)
ax[2, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[2, 1].text(-0.8, 1.6, 'HFWF', fontsize=8)
ax[2, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][5],2)), fontsize=8)







output = pd.read_csv('figalldatamodel6.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[3, 0].set_ylim(-1,2)
ax[3, 0].set_xlim(-1,2)
ax[3, 0].set_xlabel('Model $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 0].yaxis.set_ticks_position("left")
ax[3, 0].yaxis.set_label_position("left")

outputna = output[(output['ocean'] == 1.) & (output['lat'] > -35.) & (output['lat'] < 0.)]
ax[3, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][6]*x+results['origin'][6]
ax[3, 0].plot(x, y, 'b-',linewidth=1)
ax[3, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[3, 0].text(-0.8, 1.6, 'LFWF_SOWind_LDust', fontsize=8)
ax[3, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][6],2)), fontsize=8)

output = pd.read_csv('figalldatamodel7.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[3, 1].set_ylim(-1,2)
ax[3, 1].set_xlim(-1,2)
ax[3, 1].set_xlabel('Model $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 1].yaxis.set_ticks_position("right")
ax[3, 1].yaxis.set_label_position("right")


outputna = output[(output['ocean'] == 1.) & (output['lat'] > -35.) & (output['lat'] < 0.)]
ax[3, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][7]*x+results['origin'][7]
ax[3, 1].plot(x, y, 'b-',linewidth=1)
ax[3, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[3, 1].text(-0.8, 1.6, 'HFWF_SOWind_LDust', fontsize=8)
ax[3, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][7],2)), fontsize=8)

plt.savefig('scatterplot-satl.pdf', format='pdf', dpi=5000)










































results = pd.read_csv('resultsindopac.csv', index_col=False)


####################################indo-pac


fig, ax = plt.subplots(4, 2)
plt.subplots_adjust(wspace=0.08,hspace=0.13)  
fig.suptitle('Indo-Pacific',fontsize=16)

output = pd.read_csv('figalldatamodel0.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[0, 0].set_ylim(-1,2)
ax[0, 0].set_xlim(-1,2)
ax[0, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[0, 0].yaxis.set_ticks_position("left")
ax[0, 0].yaxis.set_label_position("left")
ax[0, 0].set_xticklabels([])

outputna = output[((output['ocean'] > 1.)) & (output['lat'] > -35.)]
ax[0, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][0]*x+results['origin'][0]
ax[0, 0].plot(x, y, 'b-',linewidth=1)
ax[0, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[0, 0].text(-0.8, 1.6, 'Control', fontsize=8)
ax[0, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][0],2)), fontsize=8)


output = pd.read_csv('figalldatamodel1.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[0, 1].set_ylim(-1,2)
ax[0, 1].set_xlim(-1,2)
ax[0, 1].yaxis.set_ticks_position("right")
ax[0, 1].yaxis.set_label_position("right")
ax[0, 1].set_xticklabels([])

outputna = output[((output['ocean'] > 1.)) & (output['lat'] > -35.)]
ax[0, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][1]*x+results['origin'][1]
ax[0, 1].plot(x, y, 'b-',linewidth=1)
ax[0, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[0, 1].text(-0.8, 1.6, 'LDust', fontsize=8)
ax[0, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][1],2)), fontsize=8)

output = pd.read_csv('figalldatamodel2.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[1, 0].set_ylim(-1,2)
ax[1, 0].set_xlim(-1,2)
ax[1, 0].yaxis.set_ticks_position("left")
ax[1, 0].yaxis.set_label_position("left")
ax[1, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[1, 0].set_xticklabels([])

outputna = output[((output['ocean'] > 1.)) & (output['lat'] > -35.)]
ax[1, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][2]*x+results['origin'][2]
ax[1, 0].plot(x, y, 'b-',linewidth=1)
ax[1, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[1, 0].text(-0.8, 1.6, 'SOWind', fontsize=8)
ax[1, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][2],2)), fontsize=8)

output = pd.read_csv('figalldatamodel3.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[1, 1].set_ylim(-1,2)
ax[1, 1].set_xlim(-1,2)
ax[1, 1].yaxis.set_ticks_position("right")
ax[1, 1].yaxis.set_label_position("right")
ax[1, 1].set_xticklabels([])

outputna = output[((output['ocean'] > 1.)) & (output['lat'] > -35.)]
ax[1, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][3]*x+results['origin'][3]
ax[1, 1].plot(x, y, 'b-',linewidth=1)
ax[1, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[1, 1].text(-0.8, 1.6, 'SOWind_LDust', fontsize=8)
ax[1, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][3],2)), fontsize=8)

output = pd.read_csv('figalldatamodel4.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[2, 0].set_ylim(-1,2)
ax[2, 0].set_xlim(-1,2)
ax[2, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[2, 0].yaxis.set_ticks_position("left")
ax[2, 0].yaxis.set_label_position("left")
ax[2, 0].set_xticklabels([])

outputna = output[((output['ocean'] > 1.)) & (output['lat'] > -35.)]
ax[2, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][4]*x+results['origin'][4]
ax[2, 0].plot(x, y, 'b-',linewidth=1)
ax[2, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[2, 0].text(-0.8, 1.6, 'LFWF', fontsize=8)
ax[2, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][4],2)), fontsize=8)

output = pd.read_csv('figalldatamodel5.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[2, 1].set_ylim(-1,2)
ax[2, 1].set_xlim(-1,2)
ax[2, 1].yaxis.set_ticks_position("right")
ax[2, 1].yaxis.set_label_position("right")
ax[2, 1].set_xticklabels([])


outputna = output[((output['ocean'] > 1.)) & (output['lat'] > -35.)]
ax[2, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][5]*x+results['origin'][5]
ax[2, 1].plot(x, y, 'b-',linewidth=1)
ax[2, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[2, 1].text(-0.8, 1.6, 'HFWF', fontsize=8)
ax[2, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][5],2)), fontsize=8)







output = pd.read_csv('figalldatamodel6.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[3, 0].set_ylim(-1,2)
ax[3, 0].set_xlim(-1,2)
ax[3, 0].set_xlabel('Model $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 0].yaxis.set_ticks_position("left")
ax[3, 0].yaxis.set_label_position("left")

outputna = output[((output['ocean'] > 1.)) & (output['lat'] > -35.)]
ax[3, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][6]*x+results['origin'][6]
ax[3, 0].plot(x, y, 'b-',linewidth=1)
ax[3, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[3, 0].text(-0.8, 1.6, 'LFWF_SOWind_LDust', fontsize=8)
ax[3, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][6],2)), fontsize=8)

output = pd.read_csv('figalldatamodel7.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[3, 1].set_ylim(-1,2)
ax[3, 1].set_xlim(-1,2)
ax[3, 1].set_xlabel('Model $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 1].yaxis.set_ticks_position("right")
ax[3, 1].yaxis.set_label_position("right")


outputna = output[((output['ocean'] > 1.)) & (output['lat'] > -35.)]
ax[3, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][7]*x+results['origin'][7]
ax[3, 1].plot(x, y, 'b-',linewidth=1)
ax[3, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[3, 1].text(-0.8, 1.6, 'HFWF_SOWind_LDust', fontsize=8)
ax[3, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][7],2)), fontsize=8)

plt.savefig('scatterplot-indopac.pdf', format='pdf', dpi=5000)

























results = pd.read_csv('resultsso.csv', index_col=False)


####################################so


fig, ax = plt.subplots(4, 2)
plt.subplots_adjust(wspace=0.08,hspace=0.13)  
fig.suptitle('Southern',fontsize=16)

output = pd.read_csv('figalldatamodel0.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[0, 0].set_ylim(-1,2)
ax[0, 0].set_xlim(-1,2)
ax[0, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[0, 0].yaxis.set_ticks_position("left")
ax[0, 0].yaxis.set_label_position("left")
ax[0, 0].set_xticklabels([])

outputna = output[(output['lat'] < -35.)]
ax[0, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][0]*x+results['origin'][0]
ax[0, 0].plot(x, y, 'b-',linewidth=1)
ax[0, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[0, 0].text(-0.8, 1.6, 'Control', fontsize=8)
ax[0, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][0],2)), fontsize=8)


output = pd.read_csv('figalldatamodel1.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[0, 1].set_ylim(-1,2)
ax[0, 1].set_xlim(-1,2)
ax[0, 1].yaxis.set_ticks_position("right")
ax[0, 1].yaxis.set_label_position("right")
ax[0, 1].set_xticklabels([])

outputna = output[(output['lat'] < -35.)]
ax[0, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][1]*x+results['origin'][1]
ax[0, 1].plot(x, y, 'b-',linewidth=1)
ax[0, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[0, 1].text(-0.8, 1.6, 'LDust', fontsize=8)
ax[0, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][1],2)), fontsize=8)

output = pd.read_csv('figalldatamodel2.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[1, 0].set_ylim(-1,2)
ax[1, 0].set_xlim(-1,2)
ax[1, 0].yaxis.set_ticks_position("left")
ax[1, 0].yaxis.set_label_position("left")
ax[1, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[1, 0].set_xticklabels([])

outputna = output[(output['lat'] < -35.)]
ax[1, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][2]*x+results['origin'][2]
ax[1, 0].plot(x, y, 'b-',linewidth=1)
ax[1, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[1, 0].text(-0.8, 1.6, 'SOWind', fontsize=8)
ax[1, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][2],2)), fontsize=8)

output = pd.read_csv('figalldatamodel3.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[1, 1].set_ylim(-1,2)
ax[1, 1].set_xlim(-1,2)
ax[1, 1].yaxis.set_ticks_position("right")
ax[1, 1].yaxis.set_label_position("right")
ax[1, 1].set_xticklabels([])

outputna = output[(output['lat'] < -35.)]
ax[1, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][3]*x+results['origin'][3]
ax[1, 1].plot(x, y, 'b-',linewidth=1)
ax[1, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[1, 1].text(-0.8, 1.6, 'SOWind_LDust', fontsize=8)
ax[1, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][3],2)), fontsize=8)

output = pd.read_csv('figalldatamodel4.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[2, 0].set_ylim(-1,2)
ax[2, 0].set_xlim(-1,2)
ax[2, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[2, 0].yaxis.set_ticks_position("left")
ax[2, 0].yaxis.set_label_position("left")
ax[2, 0].set_xticklabels([])

outputna = output[(output['lat'] < -35.)]
ax[2, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][4]*x+results['origin'][4]
ax[2, 0].plot(x, y, 'b-',linewidth=1)
ax[2, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[2, 0].text(-0.8, 1.6, 'LFWF', fontsize=8)
ax[2, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][4],2)), fontsize=8)

output = pd.read_csv('figalldatamodel5.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[2, 1].set_ylim(-1,2)
ax[2, 1].set_xlim(-1,2)
ax[2, 1].yaxis.set_ticks_position("right")
ax[2, 1].yaxis.set_label_position("right")
ax[2, 1].set_xticklabels([])


outputna = output[(output['lat'] < -35.)]
ax[2, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])

x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][5]*x+results['origin'][5]
ax[2, 1].plot(x, y, 'b-',linewidth=1)
ax[2, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[2, 1].text(-0.8, 1.6, 'HFWF', fontsize=8)
ax[2, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][5],2)), fontsize=8)







output = pd.read_csv('figalldatamodel6.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[3, 0].set_ylim(-1,2)
ax[3, 0].set_xlim(-1,2)
ax[3, 0].set_xlabel('Model $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 0].set_ylabel('Data $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 0].yaxis.set_ticks_position("left")
ax[3, 0].yaxis.set_label_position("left")

outputna = output[(output['lat'] < -35.)]
ax[3, 0].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][6]*x+results['origin'][6]
ax[3, 0].plot(x, y, 'b-',linewidth=1)
ax[3, 0].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[3, 0].text(-0.8, 1.6, 'LFWF_SOWind_LDust', fontsize=8)
ax[3, 0].text(1, -0.75, 'Slope = ' + str(round(results['slope'][6],2)), fontsize=8)

output = pd.read_csv('figalldatamodel7.csv', index_col=False)
output = output[output['taxon']==1.]
output = output.dropna().reset_index()
offset = output['d13cdata'].mean()-output['d13cadjust'].mean()
output['d13cadjust'] = output['d13cadjust']+offset
ax[3, 1].set_ylim(-1,2)
ax[3, 1].set_xlim(-1,2)
ax[3, 1].set_xlabel('Model $\delta^{13}C\;\;(^o/_{oo})$',fontsize=7.5)
ax[3, 1].yaxis.set_ticks_position("right")
ax[3, 1].yaxis.set_label_position("right")


outputna = output[(output['lat'] < -35.)]
ax[3, 1].plot(outputna['d13cadjust'],outputna['d13cdata'],label='N. Atl.', marker="^",ms=1,linestyle="None",color=colors[0])


x = np.linspace(-10, 10, 100) # Generates 100 points between -10 and 10
y = results['slope'][7]*x+results['origin'][7]
ax[3, 1].plot(x, y, 'b-',linewidth=1)
ax[3, 1].plot([-2,2],[-2,2], 'k-',linewidth=1)
ax[3, 1].text(-0.8, 1.6, 'HFWF_SOWind_LDust', fontsize=8)
ax[3, 1].text(1, -0.75, 'Slope = ' + str(round(results['slope'][7],2)), fontsize=8)

plt.savefig('scatterplot-so.pdf', format='pdf', dpi=5000)






colors=pd.DataFrame(['lightsteelblue','gold','red','orangered','royalblue','midnightblue','royalblue','midnightblue'])
color_list = colors[0].tolist()   # now a Python list of 8 strings

symbols=pd.DataFrame(['o','s','D','P','o','o','P','P'])
symbol_list = symbols[0].tolist()   

point_labels = ['Control','LDust','SOWind','SOWind_LDust','LFWF','HFWF','LFWF_SOWind_LDust','HFWF_SOWind_LDust']



# Panel names and their data (x = RMSE, y = R)
file_map = {
    "Global":   "resultsglobal.csv",
    "Indo-Pac.": "resultsindopac.csv",
    "S.O.":     "resultsso.csv",
    "N. Atl.":   "resultsnatl.csv",
    "S. Atl.":   "resultssatl.csv"
}




panels_data = {}
for panel, fname in file_map.items():
    df = pd.read_csv(fname)
    x = df["rmse"].values   # adjust column names as needed
    y = df["corr"].values
    panels_data[panel] = (x, y)

ylim=[(0.4,1.),(0,0.6),(0.4,1.),(0.4,1.),(0,0.6)]
xlim=[(0.6,1.),(0.3,0.6),(0.4,0.7),(0.7,1.),(0.4,0.7)]



# Create figure
fig, axes = plt.subplots(3, 2, figsize=(10, 12))
fig.subplots_adjust(hspace=0.3, wspace=0.3)

# Plot each scatter panel
for i, (row, col) in enumerate([(0,0), (1,0), (2,0), (1,1), (2,1)]):
    ax = axes[row, col]
    title = list(panels_data.keys())[i]
    x, y = panels_data[title]
    for idx, (xi, yi) in enumerate(zip(x, y)):
     ax.scatter(xi, yi,color=color_list[idx],marker=symbol_list[idx],edgecolor='black', s=100, zorder=3)
    ax.set_ylim(ylim[i])
    ax.set_xlim(xlim[i])
    ax.set_xlabel("RMSE",fontsize=16)
    ax.set_ylabel("R",fontsize=16)
    ax.set_title(title, fontweight='bold',fontsize=16)
    ax.grid(alpha=0.3)










# Legend panel
ax_legend = axes[0, 1]
ax_legend.axis('off')
#handles = [plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=color_list[i],
#                      markersize=8, markeredgecolor='black') for i in range(8)]
                      
handles = [plt.Line2D([0], [0], marker=symbol_list[i], color='w',
                      markerfacecolor=color_list[i],
                      markersize=8, markeredgecolor='black')
           for i in range(8)]                      
                      

ax_legend.legend(handles, point_labels, loc='center', frameon=False,fontsize=16)


plt.tight_layout()


plt.savefig('fig4.pdf', format='pdf', dpi=5000)


























