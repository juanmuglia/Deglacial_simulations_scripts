import pandas as pd
import glob
import os
import math
import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature



y1,y2 = 14000,16000

y3,y4 = 20000,22000
	


datapath00 = 'merged_files_newest'

datapath0 = datapath00 + "/"






datapath = glob.glob(datapath0 + "*.csv")





line=[('ocean','lon','lat','depth','d13cdata')]
linepd = pd.DataFrame(line)
linepd.to_csv('data.csv',header=False,index=False)


#cw global
for file in datapath:
    name0 = file.split(str(datapath0))[-1]
    name = name0.split("--newest_merged.csv")[0]
    data = pd.read_csv(file, index_col=False)
    taxondata = data[data["Taxon_flag"] == 1]
    basindata = taxondata[(taxondata["Ocean_flag(1=Atl.;2=Pac.;3=Ind.)"] > 0.0) & (taxondata["Latitude (degN)"] > -90.)]
    resolution=(basindata[(basindata["age_model (y BP)"]>y1)&(basindata["age_model (y BP)"]<y3)])
    if (len(resolution)>4.):
     d13cdata1 = basindata[(basindata["age_model (y BP)"] > y1)&(basindata["age_model (y BP)"] < y2)]['d13C (VPDB)'].mean()
     d13cdata2 = basindata[(basindata["age_model (y BP)"] > y3)&(basindata["age_model (y BP)"] < y4)]['d13C (VPDB)'].mean() 
     d13cdata = d13cdata1-d13cdata2
     line = pd.DataFrame([(data['Ocean_flag(1=Atl.;2=Pac.;3=Ind.)'].iloc[0],data['Longitude (degE)'].iloc[0],data['Latitude (degN)'].iloc[0],data['Site Depth (m)'].iloc[0],d13cdata)]).reset_index(drop=True)
     line = line.fillna(-999)
     if (line.iloc[0,4] >= -10) & (line.iloc[0,4] < 10):
      line.to_csv('data.csv',mode='a',header=False,index=False)




data = pd.read_csv('data.csv', index_col=False)


fig=plt.figure()
fig.suptitle('15-17 minus 20-22 ka $\delta^{13}$C$\;\;(^{o}/_{oo})$', fontsize=16, color='k')


x=data['lon']
y=data['lat']
z=data['d13cdata']
lat = y
ax12 = fig.add_subplot(2, 1, 1, projection=ccrs.PlateCarree(central_longitude=0)) 
ax12.set_extent([-180,180,-90,90])
ax12.stock_img()
ax12.coastlines()
gl=ax12.gridlines(crs=ccrs.PlateCarree(), linewidth=0.25, draw_labels=True, linestyle='--')
gl.top_labels = False
gl.right_labels = False
gl.bottom_labels = True
gl.ylabel_style = {'size': 6}
gl.xlabel_style = {'size': 6}
ax12.top_labels = False
ax12.scatter(x,y,s=30,c=z,edgecolors='none',cmap='RdBu_r', vmin=-0.6, vmax=0.6,zorder=101,linewidth=0,alpha=0.8)






ax13 = plt.subplot(2, 2, 3)    
ax14 = plt.subplot(2, 2, 4)

datar = data[data['ocean']>1.]

ax13.scatter(datar['lat'],datar['depth'],edgecolors='black',s=30,c=datar['d13cdata'],cmap='RdBu_r', vmin=-0.6, vmax=0.6,zorder=101,alpha=0.8)
ax13.set_ylim(5000., 0.)
ax13.set_xlim(90, -90)
ax13.text(80,4500,'Indo-Pacific', fontsize=10,zorder=102)
ax13.tick_params(left= True,top= True,labelsize=6.5)
ax13.yaxis.set_ticks_position("both")
ax13.yaxis.set_label_position("left")
ax13.xaxis.set_ticks_position("bottom")
ax13.set_xlabel('Latitude $^{\circ}$N',fontsize=10)
ax13.set_ylabel('Depth (m)',fontsize=10)
aux=pd.concat([datar['lat'],datar['depth'],datar['d13cdata']], axis = 1)
cbar_ax = fig.add_axes([0.83, 0.55, 0.02, 0.3])
cbar_ax.tick_params(labelsize=6.5)
pcm = ax13.pcolormesh(aux, cmap='RdBu_r', vmin=-0.6, vmax=0.6)
fig.colorbar(pcm, cax=cbar_ax,extend="both")


datar = data[data['ocean']==1.]

ax14.scatter(datar['lat'],datar['depth'],edgecolors='black',s=30,c=datar['d13cdata'],cmap='RdBu_r', vmin=-0.6, vmax=0.6,zorder=101,alpha=0.8)
ax14.set_ylim(5000., 0.)
ax14.set_xlim(-90, 90)
ax14.tick_params(right= True,top= True,labelsize=6.5)
ax14.yaxis.set_label_position("right")
ax14.yaxis.set_ticks_position("right")
ax14.yaxis.set_ticks_position("both")
ax14.xaxis.set_ticks_position("bottom")
ax14.text(-80,4500,'Atlantic', fontsize=10,zorder=102)
ax14.set_xlabel('Latitude $^{\circ}$N',fontsize=10)





plt.savefig('fig1.pdf', format='pdf', dpi=500)
plt.clf()
plt.cla()




