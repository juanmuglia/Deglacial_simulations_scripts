import pandas as pd
import glob
import os
import math
import numpy as np
import matplotlib.pyplot as plt



y1,y2 = 15000,16000

y3,y4 = 20000,21000
	

mini = -0.8
maxi = 0.8


modelpath00 = 'LFWF'
modelpath0 = modelpath00 + "/"
modelpath01 = 'HFWF'
modelpath1 = modelpath01 + "/"
modelpath02 = 'SOWind'
modelpath2 = modelpath02 + "/"
modelpath03 = 'SOWind_LDust' 
modelpath3 = modelpath03 + "/"
modelpath04 = 'LFWF_SOWind_LDust'
modelpath4 = modelpath04 + "/"
modelpath05 = 'HFWF_SOWind_LDust'
modelpath5 = modelpath05 + "/"


modelpath = glob.glob(modelpath0 + "*.csv")






fig=plt.figure()
axa = plt.subplot2grid((7,7),(0,0), colspan=3)
ax00 = plt.subplot2grid((7,7),(1,0), colspan=3)
ax01 = plt.subplot2grid((7,7),(2,0), colspan=3)
ax02 = plt.subplot2grid((7,7),(3,0), colspan=3)
ax03 = plt.subplot2grid((7,7),(4,0), colspan=3)
ax04 = plt.subplot2grid((7,7),(5,0), colspan=3)
ax05 = plt.subplot2grid((7,7),(6,0), colspan=3)

axb = plt.subplot2grid((7,7),(0,4), colspan=3)
ax10 = plt.subplot2grid((7,7),(1,4), colspan=3)
ax11 = plt.subplot2grid((7,7),(2,4), colspan=3)
ax12 = plt.subplot2grid((7,7),(3,4), colspan=3)
ax13 = plt.subplot2grid((7,7),(4,4), colspan=3)
ax14 = plt.subplot2grid((7,7),(5,4), colspan=3)
ax15 = plt.subplot2grid((7,7),(6,4), colspan=3)


plt.subplots_adjust(wspace=-0.1,hspace=0.175)  
fig.suptitle('15-17 minus 20-22 ka $\delta^{13}$C$\;\;(^{o}/_{oo})$',fontsize=16)


line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5')]
linepd = pd.DataFrame(line)
linepd.to_csv('timeslice_' + str(y1) + '-' + str(y2) + '_cw_atl.csv',header=False,index=False)





#cw atlantic
for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] == 1.0)]
    resolution=(basindata[(basindata["age"]>y1)&(basindata["age"]<y3)])
    if (len(resolution)>4.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata2 = basindata[(basindata["age"] > y3)&(basindata["age"] < y4)]['d13cdata'].mean() 
     d13cdata = d13cdata1-d13cdata2
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']       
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
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,5] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00):
      line.to_csv('timeslice_' + str(y1) + '-' + str(y2) + '_cw_atl.csv',mode='a',header=False,index=False)


output = pd.read_csv('timeslice_' + str(y1) + '-' + str(y2) + '_cw_atl.csv', index_col=False)



lat = output['lat']
depth = output['depth']



axb.scatter(lat,depth,edgecolors='none',s=15,c=output['d13cdata'],cmap='RdBu_r', vmin=mini, vmax=maxi,zorder=101)
axb.set_ylim(5000., 0.)
axb.set_xlim(-90, 90)
axb.text(-90,4700,'Data', fontsize=6,zorder=102)
axb.text(-90,-250,'Atlantic', fontsize=8,zorder=102)
axb.tick_params(right= True,top= True,labelsize=6.5)
axb.yaxis.set_ticks_position("left")
axb.xaxis.set_ticks_position("bottom")
axb.set_xticklabels([])
axb.set_yticklabels([])







ax10.scatter(lat,depth,edgecolors='none',s=15,c=output['d13cmodel0'],cmap='RdBu_r', vmin=mini, vmax=maxi,zorder=101)
ax10.set_ylim(5000., 0.)
ax10.set_xlim(-90, 90)
ax10.text(-90,4700,'LFWF', fontsize=6,zorder=102)
ax10.tick_params(right= True,top= True,labelsize=6.5)
ax10.yaxis.set_ticks_position("left")
ax10.xaxis.set_ticks_position("bottom")
ax10.set_xticklabels([])
ax10.set_yticklabels([])




ax11.scatter(lat,depth,edgecolors='none',s=15,c=output['d13cmodel1'],cmap='RdBu_r', vmin=mini, vmax=maxi,zorder=101)
ax11.set_ylim(5000., 0.)
ax11.set_xlim(-90, 90)
ax11.text(-90,4700,'HFWF', fontsize=6,zorder=102)
ax11.tick_params(right= True,top= True,labelsize=6.5)
ax11.yaxis.set_ticks_position("left")
ax11.xaxis.set_ticks_position("bottom")
ax11.set_xticklabels([])
ax11.set_yticklabels([])




aux=pd.concat([lat,depth,output['d13cdata']], axis = 1)
cbar_ax = fig.add_axes([0.915, 0.15, 0.02, 0.7])
cbar_ax.tick_params(labelsize=6.5)
pcm = ax11.pcolormesh(aux, cmap='RdBu_r', vmin=mini, vmax=maxi)
fig.colorbar(pcm, cax=cbar_ax,extend="both")


ax12.scatter(lat,depth,edgecolors='none',s=15,c=output['d13cmodel2'],cmap='RdBu_r', vmin=mini, vmax=maxi,zorder=101)
ax12.set_ylim(5000., 0.)
ax12.set_xlim(-90, 90)
ax12.text(-90,4700,'SOWind', fontsize=6,zorder=102)
ax12.tick_params(right= True,top= True,labelsize=6.5)
ax12.yaxis.set_ticks_position("left")
ax12.xaxis.set_ticks_position("bottom")
ax12.set_xticklabels([])
ax12.set_yticklabels([])



ax13.scatter(lat,depth,edgecolors='none',s=15,c=output['d13cmodel3'],cmap='RdBu_r', vmin=mini, vmax=maxi,zorder=101)
ax13.set_ylim(5000., 0.)
ax13.set_xlim(-90, 90)
ax13.text(-90,4700,'SOWind_LDust', fontsize=6,zorder=102)
ax13.tick_params(right= True,top= True,labelsize=6.5)
ax13.yaxis.set_ticks_position("left")
ax13.xaxis.set_ticks_position("bottom")
ax13.set_xticklabels([])
ax13.set_yticklabels([])




ax14.scatter(lat,depth,edgecolors='none',s=15,c=output['d13cmodel4'],cmap='RdBu_r', vmin=mini, vmax=maxi,zorder=101)
ax14.set_ylim(5000., 0.)
ax14.set_xlim(-90, 90)
ax14.text(-90,4700,'LFWF_SOWind_LDust', fontsize=6,zorder=102)
ax14.tick_params(right= True,top= True,labelsize=6.5)
ax14.yaxis.set_ticks_position("left")
ax14.xaxis.set_ticks_position("bottom")
ax14.set_xticklabels([])
ax14.set_yticklabels([])


ax15.scatter(lat,depth,edgecolors='none',s=15,c=output['d13cmodel5'],cmap='RdBu_r', vmin=mini, vmax=maxi,zorder=101)
ax15.set_ylim(5000., 0.)
ax15.set_xlim(-90, 90)
ax15.set_xlabel('Latitude $^{\circ}$N',fontsize=10)
ax15.tick_params(right= True,top= True,labelsize=6.5)
ax15.yaxis.set_ticks_position("left")
ax15.xaxis.set_ticks_position("bottom")
ax15.set_yticklabels([])
ax15.text(-90,4700,'HFWF_SOWind_LDust', fontsize=6,zorder=102)








mini = -0.5
maxi = 0.5

#mini = -1
#maxi = 1



line=[('ocean','lon','lat','depth','d13cdata','d13cmodel0','d13cmodel1','d13cmodel2','d13cmodel3','d13cmodel4','d13cmodel5')]
linepd = pd.DataFrame(line)
linepd.to_csv('timeslice_' + str(y1) + '-' + str(y2) + '_cw_pac.csv',header=False,index=False)

#cw pacific
for file in modelpath:
    name0 = file.split(str(modelpath0))[-1]
    name = name0.split(".csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["taxon"] == 1]
    basindata = taxondata[(taxondata["ocean"] > 1.0)]
    resolution=(basindata[(basindata["age"]>y1)&(basindata["age"]<y3)])
    if (len(resolution)>4.):
     d13cdata1 = basindata[(basindata["age"] > y1)&(basindata["age"] < y2)]['d13cdata'].mean()
     d13cdata2 = basindata[(basindata["age"] > y3)&(basindata["age"] < y4)]['d13cdata'].mean() 
     d13cdata = d13cdata1-d13cdata2
     model0 = pd.read_csv(modelpath0 + name + '.csv', index_col=False) 
     model1 = pd.read_csv(modelpath1 + name + '.csv', index_col=False) 
     model2 = pd.read_csv(modelpath2 + name + '.csv', index_col=False) 
     model3 = pd.read_csv(modelpath3 + name + '.csv', index_col=False) 
     model4 = pd.read_csv(modelpath4 + name + '.csv', index_col=False) 
     model5 = pd.read_csv(modelpath5 + name + '.csv', index_col=False) 
     model0['ageshift'] = model0['age']
     model1['ageshift'] = model1['age']
     model2['ageshift'] = model2['age']
     model3['ageshift'] = model3['age']
     model4['ageshift'] = model4['age']
     model5['ageshift'] = model5['age']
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
     line = pd.DataFrame([(data['ocean'].iloc[0],data['lon'].iloc[0],data['lat'].iloc[0],data['depth'].iloc[0],d13cdata, d13cmodel0, d13cmodel1, d13cmodel2, d13cmodel3, d13cmodel4, d13cmodel5)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,10] >= -10) & (line.iloc[0,5] >= -10) & (line.iloc[0,4] < 10) & (line.iloc[0,5] < 10) & (line.iloc[0,5] != 0.00) & (line.iloc[0,6] != 0.00) & (line.iloc[0,7] != 0.00):
      line.to_csv('timeslice_' + str(y1) + '-' + str(y2) + '_cw_pac.csv',mode='a',header=False,index=False)


output = pd.read_csv('timeslice_' + str(y1) + '-' + str(y2) + '_cw_pac.csv', index_col=False)




lat = output['lat']
depth = output['depth']




axa.scatter(lat,depth,edgecolors='none',s=15,c=output['d13cdata'],cmap='RdBu_r', vmin=mini, vmax=maxi,zorder=101)
axa.set_ylim(5000., 0.)
axa.set_xlim(90, -90)
axa.set_ylabel('Depth (m)',fontsize=7)
axa.tick_params(right= True,top= True,labelsize=6.5)
axa.yaxis.set_ticks_position("left")
axa.yaxis.set_label_position("left")
axa.xaxis.set_ticks_position("bottom")
axa.text(90,4700,'Data', fontsize=6,zorder=102)
axa.text(90,-250,'Indo-Pacific', fontsize=8,zorder=102)





ax00.scatter(lat,depth,edgecolors='none',s=15,c=output['d13cmodel0'],cmap='RdBu_r', vmin=mini, vmax=maxi,zorder=101)
ax00.set_ylim(5000., 0.)
ax00.set_xlim(90, -90)
ax00.set_ylabel('Depth (m)',fontsize=7)
ax00.text(90,4700,'LFWF', fontsize=6,zorder=102)
ax00.tick_params(right= True,top= True,labelsize=6.5)
ax00.yaxis.set_ticks_position("left")
ax00.yaxis.set_label_position("left")
ax00.xaxis.set_ticks_position("bottom")





ax01.scatter(lat,depth,edgecolors='none',s=15,c=output['d13cmodel1'],cmap='RdBu_r', vmin=mini, vmax=maxi,zorder=101)
ax01.set_ylim(5000., 0.)
ax01.set_xlim(90, -90)
ax01.text(90,4700,'HFWF', fontsize=6,zorder=102)
ax01.set_ylabel('Depth (m)',fontsize=7)
ax01.tick_params(right= True,top= True,labelsize=6.5)
ax01.yaxis.set_ticks_position("left")
ax01.yaxis.set_label_position("left")
ax01.xaxis.set_ticks_position("bottom")




aux=pd.concat([lat,depth,output['d13cdata']], axis = 1)
cbar_ax = fig.add_axes([0.48, 0.15, 0.02, 0.7])
cbar_ax.tick_params(labelsize=6.5)
pcm = ax01.pcolormesh(aux, cmap='RdBu_r', vmin=mini, vmax=maxi)
fig.colorbar(pcm, cax=cbar_ax,extend="both")


ax02.scatter(lat,depth,edgecolors='none',s=15,c=output['d13cmodel2'],cmap='RdBu_r', vmin=mini, vmax=maxi,zorder=101)
ax02.set_ylim(5000., 0.)
ax02.set_xlim(90, -90)
ax02.set_ylabel('Depth (m)',fontsize=7)
ax02.text(90,4700,'SOWind', fontsize=6,zorder=102)
ax02.tick_params(right= True,top= True,labelsize=6.5)
ax02.yaxis.set_ticks_position("left")
ax02.yaxis.set_label_position("left")
ax02.xaxis.set_ticks_position("bottom")

ax03.scatter(lat,depth,edgecolors='none',s=15,c=output['d13cmodel3'],cmap='RdBu_r', vmin=mini, vmax=maxi,zorder=101)
ax03.set_ylim(5000., 0.)
ax03.set_xlim(90, -90)
ax03.set_ylabel('Depth (m)',fontsize=7)
ax03.text(90,4700,'SOWind_LDust', fontsize=6,zorder=102)
ax03.tick_params(right= True,top= True,labelsize=6.5)
ax03.yaxis.set_ticks_position("left")
ax03.yaxis.set_label_position("left")
ax03.xaxis.set_ticks_position("bottom")





ax04.scatter(lat,depth,edgecolors='none',s=15,c=output['d13cmodel4'],cmap='RdBu_r', vmin=mini, vmax=maxi,zorder=101)
ax04.set_ylim(5000., 0.)
ax04.set_xlim(90, -90)
ax04.set_ylabel('Depth (m)',fontsize=7)
ax04.text(90,4700,'LFWF_SOWind_LDust', fontsize=6,zorder=102)
ax04.tick_params(right= True,top= True,labelsize=6.5)
ax04.yaxis.set_ticks_position("left")
ax04.yaxis.set_label_position("left")
ax04.xaxis.set_ticks_position("bottom")

ax05.scatter(lat,depth,edgecolors='none',s=15,c=output['d13cmodel5'],cmap='RdBu_r', vmin=mini, vmax=maxi,zorder=101)
ax05.set_ylim(5000., 0.)
ax05.set_xlim(90, -90)
ax05.text(90,4700,'HFWF_SOWind_LDust', fontsize=6,zorder=102, color = 'k')
ax05.tick_params(right= True,top= True,labelsize=6.5)
ax05.yaxis.set_ticks_position("left")
ax05.yaxis.set_label_position("left")
ax05.xaxis.set_ticks_position("bottom")
ax05.set_ylabel('Depth (m)',fontsize=7)
ax05.set_xlabel('Latitude $^{\circ}$N',fontsize=10)






plt.savefig('figS6.pdf', format='pdf', dpi=500)
plt.clf()
plt.cla()













