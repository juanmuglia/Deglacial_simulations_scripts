import pandas as pd
import glob
import os
import math
import numpy as np
import scipy.signal
from scipy.signal import savgol_filter
import matplotlib.pyplot as plt


y3,y4 = 19000,14000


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


line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)


lineresults=[('age','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
lineresults = pd.DataFrame(lineresults)
lineresults.to_csv('nadw-aabwdiff.csv',header=False,index=False)

modelpath = glob.glob(modelpath0 + "*.csv")







y1,y2 = 14000,14500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&(sort['ocean']==1.)]
sortna1=sortna.reset_index()

nadw=sortna1[sortna1['depth']<2500]['d13cdata'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cdata'].mean()
diffdata=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel0'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel0'].mean()
diffmodel0=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel1'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel1'].mean()
diffmodel1=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel2'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel2'].mean()
diffmodel2=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel3'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel3'].mean()
diffmodel3=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel4'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel4'].mean()
diffmodel4=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel5'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel5'].mean()
diffmodel5=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel6'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel6'].mean()
diffmodel6=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel7'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel7'].mean()
diffmodel7=nadw-aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('nadw-aabwdiff.csv',mode='a',header=False,index=False)




line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 14500,15000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&(sort['ocean']==1.)]
sortna1=sortna.reset_index()

nadw=sortna1[sortna1['depth']<2500]['d13cdata'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cdata'].mean()
diffdata=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel0'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel0'].mean()
diffmodel0=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel1'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel1'].mean()
diffmodel1=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel2'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel2'].mean()
diffmodel2=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel3'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel3'].mean()
diffmodel3=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel4'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel4'].mean()
diffmodel4=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel5'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel5'].mean()
diffmodel5=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel6'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel6'].mean()
diffmodel6=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel7'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel7'].mean()
diffmodel7=nadw-aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('nadw-aabwdiff.csv',mode='a',header=False,index=False)





line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 15000,15500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&(sort['ocean']==1.)]
sortna1=sortna.reset_index()

nadw=sortna1[sortna1['depth']<2500]['d13cdata'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cdata'].mean()
diffdata=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel0'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel0'].mean()
diffmodel0=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel1'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel1'].mean()
diffmodel1=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel2'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel2'].mean()
diffmodel2=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel3'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel3'].mean()
diffmodel3=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel4'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel4'].mean()
diffmodel4=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel5'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel5'].mean()
diffmodel5=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel6'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel6'].mean()
diffmodel6=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel7'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel7'].mean()
diffmodel7=nadw-aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('nadw-aabwdiff.csv',mode='a',header=False,index=False)






line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 15500,16000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&(sort['ocean']==1.)]
sortna1=sortna.reset_index()

nadw=sortna1[sortna1['depth']<2500]['d13cdata'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cdata'].mean()
diffdata=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel0'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel0'].mean()
diffmodel0=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel1'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel1'].mean()
diffmodel1=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel2'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel2'].mean()
diffmodel2=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel3'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel3'].mean()
diffmodel3=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel4'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel4'].mean()
diffmodel4=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel5'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel5'].mean()
diffmodel5=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel6'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel6'].mean()
diffmodel6=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel7'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel7'].mean()
diffmodel7=nadw-aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('nadw-aabwdiff.csv',mode='a',header=False,index=False)





line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 16000,16500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&(sort['ocean']==1.)]
sortna1=sortna.reset_index()

nadw=sortna1[sortna1['depth']<2500]['d13cdata'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cdata'].mean()
diffdata=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel0'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel0'].mean()
diffmodel0=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel1'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel1'].mean()
diffmodel1=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel2'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel2'].mean()
diffmodel2=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel3'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel3'].mean()
diffmodel3=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel4'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel4'].mean()
diffmodel4=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel5'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel5'].mean()
diffmodel5=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel6'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel6'].mean()
diffmodel6=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel7'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel7'].mean()
diffmodel7=nadw-aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('nadw-aabwdiff.csv',mode='a',header=False,index=False)






line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 16500,17000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&(sort['ocean']==1.)]
sortna1=sortna.reset_index()

nadw=sortna1[sortna1['depth']<2500]['d13cdata'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cdata'].mean()
diffdata=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel0'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel0'].mean()
diffmodel0=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel1'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel1'].mean()
diffmodel1=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel2'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel2'].mean()
diffmodel2=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel3'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel3'].mean()
diffmodel3=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel4'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel4'].mean()
diffmodel4=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel5'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel5'].mean()
diffmodel5=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel6'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel6'].mean()
diffmodel6=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel7'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel7'].mean()
diffmodel7=nadw-aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('nadw-aabwdiff.csv',mode='a',header=False,index=False)




line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 17000,17500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&(sort['ocean']==1.)]
sortna1=sortna.reset_index()

nadw=sortna1[sortna1['depth']<2500]['d13cdata'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cdata'].mean()
diffdata=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel0'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel0'].mean()
diffmodel0=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel1'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel1'].mean()
diffmodel1=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel2'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel2'].mean()
diffmodel2=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel3'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel3'].mean()
diffmodel3=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel4'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel4'].mean()
diffmodel4=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel5'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel5'].mean()
diffmodel5=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel6'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel6'].mean()
diffmodel6=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel7'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel7'].mean()
diffmodel7=nadw-aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('nadw-aabwdiff.csv',mode='a',header=False,index=False)






line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 17500,18000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&(sort['ocean']==1.)]
sortna1=sortna.reset_index()

nadw=sortna1[sortna1['depth']<2500]['d13cdata'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cdata'].mean()
diffdata=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel0'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel0'].mean()
diffmodel0=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel1'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel1'].mean()
diffmodel1=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel2'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel2'].mean()
diffmodel2=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel3'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel3'].mean()
diffmodel3=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel4'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel4'].mean()
diffmodel4=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel5'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel5'].mean()
diffmodel5=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel6'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel6'].mean()
diffmodel6=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel7'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel7'].mean()
diffmodel7=nadw-aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('nadw-aabwdiff.csv',mode='a',header=False,index=False)









line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 18000,18500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&(sort['ocean']==1.)]
sortna1=sortna.reset_index()

nadw=sortna1[sortna1['depth']<2500]['d13cdata'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cdata'].mean()
diffdata=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel0'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel0'].mean()
diffmodel0=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel1'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel1'].mean()
diffmodel1=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel2'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel2'].mean()
diffmodel2=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel3'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel3'].mean()
diffmodel3=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel4'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel4'].mean()
diffmodel4=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel5'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel5'].mean()
diffmodel5=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel6'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel6'].mean()
diffmodel6=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel7'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel7'].mean()
diffmodel7=nadw-aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('nadw-aabwdiff.csv',mode='a',header=False,index=False)















line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 18500,19000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&(sort['ocean']==1.)]
sortna1=sortna.reset_index()

nadw=sortna1[sortna1['depth']<2500]['d13cdata'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cdata'].mean()
diffdata=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel0'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel0'].mean()
diffmodel0=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel1'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel1'].mean()
diffmodel1=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel2'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel2'].mean()
diffmodel2=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel3'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel3'].mean()
diffmodel3=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel4'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel4'].mean()
diffmodel4=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel5'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel5'].mean()
diffmodel5=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel6'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel6'].mean()
diffmodel6=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel7'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel7'].mean()
diffmodel7=nadw-aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('nadw-aabwdiff.csv',mode='a',header=False,index=False)










line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 19000,19500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&(sort['ocean']==1.)]
sortna1=sortna.reset_index()

nadw=sortna1[sortna1['depth']<2500]['d13cdata'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cdata'].mean()
diffdata=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel0'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel0'].mean()
diffmodel0=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel1'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel1'].mean()
diffmodel1=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel2'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel2'].mean()
diffmodel2=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel3'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel3'].mean()
diffmodel3=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel4'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel4'].mean()
diffmodel4=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel5'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel5'].mean()
diffmodel5=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel6'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel6'].mean()
diffmodel6=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel7'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel7'].mean()
diffmodel7=nadw-aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('nadw-aabwdiff.csv',mode='a',header=False,index=False)








line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 19500,20000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&(sort['ocean']==1.)]
sortna1=sortna.reset_index()

nadw=sortna1[sortna1['depth']<2500]['d13cdata'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cdata'].mean()
diffdata=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel0'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel0'].mean()
diffmodel0=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel1'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel1'].mean()
diffmodel1=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel2'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel2'].mean()
diffmodel2=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel3'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel3'].mean()
diffmodel3=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel4'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel4'].mean()
diffmodel4=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel5'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel5'].mean()
diffmodel5=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel6'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel6'].mean()
diffmodel6=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel7'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel7'].mean()
diffmodel7=nadw-aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('nadw-aabwdiff.csv',mode='a',header=False,index=False)









line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 20000,20500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&(sort['ocean']==1.)]
sortna1=sortna.reset_index()

nadw=sortna1[sortna1['depth']<2500]['d13cdata'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cdata'].mean()
diffdata=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel0'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel0'].mean()
diffmodel0=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel1'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel1'].mean()
diffmodel1=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel2'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel2'].mean()
diffmodel2=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel3'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel3'].mean()
diffmodel3=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel4'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel4'].mean()
diffmodel4=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel5'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel5'].mean()
diffmodel5=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel6'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel6'].mean()
diffmodel6=nadw-aabw

nadw=sortna1[sortna1['depth']<2500]['d13cmodel7'].mean()
aabw=sortna1[sortna1['depth']>2500]['d13cmodel7'].mean()
diffmodel7=nadw-aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('nadw-aabwdiff.csv',mode='a',header=False,index=False)







##############################################################3
##########################################################
##############################################################
################################################



lineresults=[('age','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
lineresults = pd.DataFrame(lineresults)
lineresults.to_csv('so.csv',header=False,index=False)



line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 14000,14500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']<-30)]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('so.csv',mode='a',header=False,index=False)




line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 14500,15000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']<-30)]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('so.csv',mode='a',header=False,index=False)





line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 15000,15500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']<-30)]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('so.csv',mode='a',header=False,index=False)






line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 15500,16000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']<-30)]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('so.csv',mode='a',header=False,index=False)





line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 16000,16500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']<-30)]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('so.csv',mode='a',header=False,index=False)






line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 16500,17000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']<-30)]

sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('so.csv',mode='a',header=False,index=False)




line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 17000,17500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']<-30)]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('so.csv',mode='a',header=False,index=False)






line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 17500,18000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']<-30)]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('so.csv',mode='a',header=False,index=False)









line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 18000,18500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']<-30)]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('so.csv',mode='a',header=False,index=False)















line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 18500,19000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']<-30)]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('so.csv',mode='a',header=False,index=False)










line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 19000,19500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']<-30)]

sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('so.csv',mode='a',header=False,index=False)








line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 19500,20000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']<-30)]

sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('so.csv',mode='a',header=False,index=False)









line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 20000,20500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,11] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,11] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']<-30)]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('so.csv',mode='a',header=False,index=False)






##############################################################3
##########################################################
##############################################################
################################################






lineresults=[('age','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
lineresults = pd.DataFrame(lineresults)
lineresults.to_csv('INDOPAC.csv',header=False,index=False)



line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 14000,14500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,10] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&((sort['ocean']>1.))]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('INDOPAC.csv',mode='a',header=False,index=False)




line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 14500,15000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,10] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&((sort['ocean']>1.))]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('INDOPAC.csv',mode='a',header=False,index=False)





line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 15000,15500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,10] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&((sort['ocean']>1.))]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('INDOPAC.csv',mode='a',header=False,index=False)






line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 15500,16000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,10] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&((sort['ocean']>1.))]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('INDOPAC.csv',mode='a',header=False,index=False)





line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 16000,16500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,10] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&((sort['ocean']>1.))]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('INDOPAC.csv',mode='a',header=False,index=False)






line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 16500,17000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,10] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&((sort['ocean']>1.))]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('INDOPAC.csv',mode='a',header=False,index=False)




line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 17000,17500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,10] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&((sort['ocean']>1.))]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('INDOPAC.csv',mode='a',header=False,index=False)






line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 17500,18000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,10] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&((sort['ocean']>1.))]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('INDOPAC.csv',mode='a',header=False,index=False)









line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 18000,18500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,10] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&((sort['ocean']>1.))]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('INDOPAC.csv',mode='a',header=False,index=False)















line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 18500,19000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,10] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&((sort['ocean']>1.))]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('INDOPAC.csv',mode='a',header=False,index=False)










line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 19000,19500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,10] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&((sort['ocean']>1.))]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('INDOPAC.csv',mode='a',header=False,index=False)








line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 19500,20000	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,10] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&((sort['ocean']>1.))]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('INDOPAC.csv',mode='a',header=False,index=False)









line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('d13c_global.csv',header=False,index=False)

y1,y2 = 20000,20500	


for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y4)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata = d13cdata1
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model6 = pd.read_csv(modelpath6 + name + '.csv', index_col=False) 
     model7 = pd.read_csv(modelpath7 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']                    
     model6['ageshift'] = model6['age']                    
     model7['ageshift'] = model7['age']                    
     hs1 = model0[(model0['ageshift'] > y1) & (model0['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel0 = (hs1)*0.74+0.19
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel1 = (hs1)*0.74+0.19
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel2 = (hs1)*0.74+0.19    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel3 = (hs1)*0.74+0.19       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel4 = (hs1)*0.74+0.19       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel5 = (hs1)*0.74+0.19  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel6 = (hs1)*0.74+0.19  
     hs1 = model7[(model7['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     d13cmodel7 = (hs1)*0.74+0.19           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,10] >= -10):
      line.to_csv('d13c_global.csv',mode='a',header=False,index=False)


output = pd.read_csv('d13c_global.csv', index_col=False)

sort=output.sort_values("depth")
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)&((sort['ocean']>1.))]
sortna1=sortna.reset_index()

nadw=sortna1['d13cdata'].mean()
aabw=sortna1['d13cdata'].mean()
diffdata=aabw

nadw=sortna1['d13cmodel0'].mean()
aabw=sortna1['d13cmodel0'].mean()
diffmodel0=aabw

nadw=sortna1['d13cmodel1'].mean()
aabw=sortna1['d13cmodel1'].mean()
diffmodel1=aabw

nadw=sortna1['d13cmodel2'].mean()
aabw=sortna1['d13cmodel2'].mean()
diffmodel2=aabw

nadw=sortna1['d13cmodel3'].mean()
aabw=sortna1['d13cmodel3'].mean()
diffmodel3=aabw

nadw=sortna1['d13cmodel4'].mean()
aabw=sortna1['d13cmodel4'].mean()
diffmodel4=aabw

nadw=sortna1['d13cmodel5'].mean()
aabw=sortna1['d13cmodel5'].mean()
diffmodel5=aabw

nadw=sortna1['d13cmodel6'].mean()
aabw=sortna1['d13cmodel6'].mean()
diffmodel6=aabw

nadw=sortna1['d13cmodel7'].mean()
aabw=sortna1['d13cmodel7'].mean()
diffmodel7=aabw


results=pd.DataFrame([((y2+y1)/2,diffdata,diffmodel0,diffmodel1,diffmodel2,diffmodel3,diffmodel4,diffmodel5,diffmodel6,diffmodel7)])
results.to_csv('INDOPAC.csv',mode='a',header=False,index=False)




os.remove('d13c_global.csv')











colors=pd.DataFrame(['lightsteelblue','gold','red','orangered','royalblue','midnightblue','royalblue','midnightblue'])

line=pd.DataFrame(['solid','dotted','dashed','dashdot','solid','solid','dashdot','dashdot'])

names=['Control','LDust','SOWind','SOWind_LDust','LFWF','HFWF','LFWF_SOWind_LDust','HFWF_SOWind_LDust']




fig = plt.figure(figsize=(5, 5))
plt.subplots_adjust(left=0.14)  
spec = fig.add_gridspec(3, 2)
ax0 = fig.add_subplot(spec[0, 0])
ax1 = fig.add_subplot(spec[1, 0])
ax2 = fig.add_subplot(spec[2, 0])
fig.align_ylabels()



aabwnadw = pd.read_csv('nadw-aabwdiff.csv', index_col=False)
aabwnadw = aabwnadw[aabwnadw['d13cdata']>-10.]
#smooth curve:
data=pd.Series(aabwnadw['d13cdata'])
aabwnadw['filter']=savgol_filter(data, 3, 0)


ax0.plot(aabwnadw['age']/1000.,aabwnadw['filter'],linewidth=1.5,color='k',label='Data',marker="o")
ax0.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel0']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[0,0],linestyle=line.iloc[0,0],label=names[0])
ax0.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel1']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[1,0],linestyle=line.iloc[1,0],label=names[1])
ax0.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel2']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[2,0],linestyle=line.iloc[2,0],label=names[2])
ax0.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel3']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[3,0],linestyle=line.iloc[3,0],label=names[3])
ax0.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel4']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[4,0],linestyle=line.iloc[4,0],label=names[4])
ax0.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel5']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[5,0],linestyle=line.iloc[5,0],label=names[5])
ax0.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel6']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[6,0],linestyle=line.iloc[6,0],label=names[6])
ax0.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel7']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[7,0],linestyle=line.iloc[7,0],label=names[7])







aabwnadw = pd.read_csv('so.csv', index_col=False)
aabwnadw = aabwnadw[aabwnadw['d13cdata']>-10.]
#smooth curve:
data=pd.Series(aabwnadw['d13cdata'])
aabwnadw['filter']=savgol_filter(data, 3, 0)




ax1.plot(aabwnadw['age']/1000.,aabwnadw['filter'],linewidth=1.5,color='k',label='Data',marker="o")
ax1.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel0']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[0,0],linestyle=line.iloc[0,0],label=names[0])
ax1.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel1']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[1,0],linestyle=line.iloc[1,0],label=names[1])
ax1.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel2']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[2,0],linestyle=line.iloc[2,0],label=names[2])
ax1.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel3']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[3,0],linestyle=line.iloc[3,0],label=names[3])
ax1.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel4']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[4,0],linestyle=line.iloc[4,0],label=names[4])
ax1.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel5']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[5,0],linestyle=line.iloc[5,0],label=names[5])
ax1.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel6']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[6,0],linestyle=line.iloc[6,0],label=names[6])
ax1.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel7']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[7,0],linestyle=line.iloc[7,0],label=names[7])









aabwnadw = pd.read_csv('INDOPAC.csv', index_col=False)
aabwnadw = aabwnadw[aabwnadw['d13cdata']>-10.]
#smooth curve:
data=pd.Series(aabwnadw['d13cdata'])
aabwnadw['filter']=savgol_filter(data, 3, 0)




ax2.plot(aabwnadw['age']/1000.,aabwnadw['filter'],linewidth=1.5,color='k',label='Data',marker="o")
ax2.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel0']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[0,0],linestyle=line.iloc[0,0],label=names[0])
ax2.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel1']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[1,0],linestyle=line.iloc[1,0],label=names[1])
ax2.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel2']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[2,0],linestyle=line.iloc[2,0],label=names[2])
ax2.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel3']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[3,0],linestyle=line.iloc[3,0],label=names[3])
ax2.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel4']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[4,0],linestyle=line.iloc[4,0],label=names[4])
ax2.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel5']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[5,0],linestyle=line.iloc[5,0],label=names[5])
ax2.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel6']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[6,0],linestyle=line.iloc[6,0],label=names[6])
ax2.plot(aabwnadw['age']/1000.,aabwnadw['d13cmodel7']+aabwnadw['filter'][12]-aabwnadw['d13cmodel0'][12],linewidth=1.5,color=colors.iloc[7,0],linestyle=line.iloc[7,0],label=names[7])












ax0.set_ylim(0.1,0.8)
ax0.set_xlim(14.5,21)
ax0.set_ylabel('$\Delta\delta^{13}$C ($^o/_{oo}$)',fontsize=8)
ax0.yaxis.set_ticks_position("left")
ax0.yaxis.set_label_position("left")
ax0.set_xticklabels([])
ax0.tick_params(axis='both', which='major', labelsize=8)
fig_trans = fig.transFigure.inverted()
ax0.spines[['right', 'top','bottom']].set_visible(False)
ax0.set_xticks([])
ax0.text(14.4, 0.85, 'b)', fontsize=8)






ax1.set_xlim(14.5,21)
ax1.set_ylabel('$\delta^{13}$C ($^o/_{oo}$)',fontsize=8)
ax1.yaxis.set_ticks_position("left")
ax1.yaxis.set_label_position("left")
ax1.tick_params(axis='both', which='major', labelsize=8)
ax1.spines[['right', 'top','bottom']].set_visible(False)
ax1.text(14.4, 0.32, 'c)', fontsize=8)
ax1.set_xticks([])
ax1.set_xticklabels([])


ax2.set_xlim(14.5,21)
ax2.set_ylabel('$\delta^{13}$C ($^o/_{oo}$)',fontsize=8)
ax2.set_xlabel('Time (ka BP)',fontsize=10)
ax2.yaxis.set_ticks_position("left")
ax2.yaxis.set_label_position("left")
ax2.tick_params(axis='both', which='major', labelsize=8)
ax2.spines[['right', 'top']].set_visible(False)
ax2.text(14.4, 0., 'd)', fontsize=8)


plt.savefig('fig3bcd.pdf', format='pdf', dpi=5000, transparent=True)









