import pandas as pd
import glob
import os
import math
import numpy as np
import matplotlib.pyplot as plt




line=[('ocean','taxon','lon','lat','depth','age','modeld13c','datad13c')]
linepd = pd.DataFrame(line)

y1,y2 = 14000,16000

y3,y4 = 19000,21000


colors=pd.DataFrame(['lightsteelblue','gold','red','orangered','royalblue','midnightblue','royalblue','midnightblue'])

linestyles=pd.DataFrame(['solid','dotted','dashed','dashdot','solid','solid','dashdot','dashdot'])

modellabels=['Control','LDust','SOWind','SOWind_LDust','LFWF','HFWF','LFWF_SOWind_LDust','HFWF_SOWind_LDust']






bins=pd.Series(np.arange(-250,6250,500))

labels=pd.Series(np.arange(0,6000,500))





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






line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5','d13cmodel6','d13cmodel7')]
linepd = pd.DataFrame(line)
linepd.to_csv('tsvp_' + str(y1) + '-' + str(y2) + '_cw_global.csv',header=False,index=False)


#cw global
for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 0.0) & (taxondata["lat"] > -90.)]
    resolution=(basindata[(basindata["age"]>y1)&(basindata["age"]<y3)])
    if (len(resolution)>5.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata2 = basindata[(basindata["age"] > y3)&(basindata["age"] < y4)]['d13cdata'].mean() 
     d13cdata = d13cdata1-d13cdata2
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
     lgm = model0[(model0['ageshift'] > y3) & (model0['ageshift'] < y4)]['d13cmodel'].mean()
     d13cmodel0 = (hs1-lgm)*0.74
     hs1 = model1[(model1['ageshift'] > y1) & (model1['ageshift'] < y2)]['d13cmodel'].mean()
     lgm = model1[(model1['ageshift'] > y3) & (model1['ageshift'] < y4)]['d13cmodel'].mean()
     d13cmodel1 = (hs1-lgm)*0.74
     hs1 = model2[(model2['ageshift'] > y1) & (model2['ageshift'] < y2)]['d13cmodel'].mean()
     lgm = model2[(model2['ageshift'] > y3) & (model2['ageshift'] < y4)]['d13cmodel'].mean()
     d13cmodel2 = (hs1-lgm)*0.74    
     hs1 = model3[(model3['ageshift'] > y1) & (model3['ageshift'] < y2)]['d13cmodel'].mean()
     lgm = model3[(model3['ageshift'] > y3) & (model3['ageshift'] < y4)]['d13cmodel'].mean()
     d13cmodel3 = (hs1-lgm)*0.74       
     hs1 = model4[(model4['ageshift'] > y1) & (model4['ageshift'] < y2)]['d13cmodel'].mean()
     lgm = model4[(model4['ageshift'] > y3) & (model4['ageshift'] < y4)]['d13cmodel'].mean()
     d13cmodel4 = (hs1-lgm)*0.74       
     hs1 = model5[(model5['ageshift'] > y1) & (model5['ageshift'] < y2)]['d13cmodel'].mean()
     lgm = model5[(model5['ageshift'] > y3) & (model5['ageshift'] < y4)]['d13cmodel'].mean()
     d13cmodel5 = (hs1-lgm)*0.74  
     hs1 = model6[(model6['ageshift'] > y1) & (model6['ageshift'] < y2)]['d13cmodel'].mean()
     lgm = model6[(model6['ageshift'] > y3) & (model6['ageshift'] < y4)]['d13cmodel'].mean()
     d13cmodel6 = (hs1-lgm)*0.74  
     hs1 = model7[(model5['ageshift'] > y1) & (model7['ageshift'] < y2)]['d13cmodel'].mean()
     lgm = model7[(model5['ageshift'] > y3) & (model7['ageshift'] < y4)]['d13cmodel'].mean()
     d13cmodel7 = (hs1-lgm)*0.74           
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5,d13cmodel6,d13cmodel7)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00) & (line.iloc[0,10] >= -10):
      line.to_csv('tsvp_' + str(y1) + '-' + str(y2) + '_cw_global.csv',mode='a',header=False,index=False)








output = pd.read_csv('tsvp_' + str(y1) + '-' + str(y2) + '_cw_global.csv', index_col=False)

sort=output.sort_values("depth")
sort = sort[sort['ocean']==1.]
sortna = sort[(sort['lat']>-40)&(sort['lat']<40)]
bind = pd.cut(sortna['depth'], bins=bins, labels=labels)
allbinned = pd.concat([bind,sortna],axis=1)
allbinned.columns.values[0] = 'depthb'
allbinned1=allbinned.reset_index()
databinned = sortna.groupby('depth').mean()
databinned1 = allbinned1.groupby('depthb').mean()
databinned2=databinned1.reset_index()
databinned3=databinned2.drop(columns=['index','ocean','depth','lon','lat'])
rms=allbinned1.groupby('depthb').var()['d13cdata'].pow(1./2).reset_index()
rms.columns=['depthb','rms']





fig = plt.figure(figsize=(4.5, 4.5))
plt.subplots_adjust(wspace=0.18,hspace=0.5)  
spec = fig.add_gridspec(1, 2)

ax0 = fig.add_subplot(spec[0, 0])





for index in range(0,8):
 ax0.plot(databinned3['d13cmodel' + str(index)],np.array(databinned3['depthb']),linewidth=1.5,color=colors.iloc[index,0],label=modellabels[index],linestyle=linestyles.iloc[index,0])

ax0.plot([0,0],[4000,0], color='green',linewidth=2,alpha=0.5)
ax0.plot(databinned3['d13cdata'],np.array(databinned3['depthb']),linewidth=1.5,color='Black',label='Data',marker="o") 

ax0.set_ylim(4000.,500)
ax0.set_xlim(-0.5,0.5)
ax0.set_ylabel('Depth (m)',fontsize=10)
ax0.set_xlabel('$\Delta\delta^{13}$C $(^o/_{oo})$',fontsize=10)
ax0.text(-0.45, 600, 'a)', fontsize=8)
ax0.xaxis.set_major_locator(plt.MaxNLocator(5))
ax0.tick_params(axis='both', which='major', labelsize=8)
ax0.spines[['right', 'top']].set_visible(False)
ax0.legend(fontsize=6,ncol=1, bbox_to_anchor=(0.6, 0.4), handlelength=3)



plt.savefig('fig3a.pdf', format='pdf', dpi=5000)

