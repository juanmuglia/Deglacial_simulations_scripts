import pandas as pd
import glob
import os
import math
import numpy as np
import matplotlib.pyplot as plt

col_names=["time", "amoc25", "amocdepth", "expo", "co2", "dc13"]



modelfiles=pd.DataFrame([
'Control.csv',  
'LDust.csv',  
'SOWind.csv',  
'SOWind_LDust.csv',
'LFWF.csv',  
'HFWF.csv',    
'LFWF_SOWind_LDust.csv',     
'HFWF_SOWind_LDust.csv',  
])




colors=pd.DataFrame(['lightsteelblue','gold','red','orangered','royalblue','midnightblue','royalblue','midnightblue'])

line=pd.DataFrame(['solid','dotted','dashed','dashdot','solid','solid','dashdot','dashdot'])

names=['Control','LDust','SOWind','SOWind_LDust','LFWF','HFWF','LFWF_SOWind_LDust','HFWF_SOWind_LDust']

data = pd.read_csv('bauska-16_data.csv')
data['age_calBP'] = data['age_calBP']*(-1)
data = data[(data['age_calBP']>14000) & (data['age_calBP']<22000)]
data['age_calBP'] = data['age_calBP']/1000.
data = data.reindex(index=data.index[::-1])


data2 = pd.read_csv('CO2_stack_156k_raw.csv')
data2 = data2[(data2['Age [ka BP]']>14) & (data2['Age [ka BP]']<21)]
data2 = data2.reindex(index=data2.index[::-1])


fig = plt.figure(figsize=(3, 6), tight_layout=True)
plt.subplots_adjust(left=0.1, right=0.9, bottom=0.3, top=4)
spec = fig.add_gridspec(4, 1)
ax0 = fig.add_subplot(spec[0, 0])
ax1 = fig.add_subplot(spec[1, 0])
ax2 = fig.add_subplot(spec[2, 0])
ax3 = fig.add_subplot(spec[3, 0])
fig.align_ylabels()

ax2.scatter(data2['Age [ka BP]'],data2['CO2 [umol/mol]'],c='black',label='Data', marker="o",s=2) 
ax3.scatter(data['age_calBP'],data['d13C_CO2_vpdb'],label='Data', marker="o",s=2,c='black')

for index in range(0,len(modelfiles)):
 model = pd.read_csv(modelfiles.iloc[index,0],names=col_names)
 model['time'] = model['time']*(-1) 
 model = model[(model['time']>14000) & (model['time']<22000)]
 model['time'] = model['time']/1000.
 model['amocdepth'] = model['amocdepth']/1000
 ax0.plot(model['time'],model['amoc25'],linewidth=1.5,color=colors.iloc[index,0],linestyle=line.iloc[index,0],label=names[index],alpha=0.7)
 ax1.plot(model['time'],model['amocdepth'],linewidth=1.5,color=colors.iloc[index,0],linestyle=line.iloc[index,0],label=names[index],alpha=0.7)
 ax2.plot(model['time'],model['co2']-10.,linewidth=1.5,color=colors.iloc[index,0],linestyle=line.iloc[index,0],alpha=0.7)
 ax3.plot(model['time'],model['dc13'],linewidth=1.5,color=colors.iloc[index,0],linestyle=line.iloc[index,0],alpha=0.7)


  
ax0.set_ylim(0,20)
ax0.set_xlim(15,21)
ax0.set_ylabel('AMOC transport (Sv)',fontsize=8)
ax0.yaxis.set_ticks_position("left")
ax0.yaxis.set_label_position("left")
ax0.set_xticklabels([])
ax0.tick_params(axis='both', which='major', labelsize=8)
fig_trans = fig.transFigure.inverted()
legend1 = ax0.legend(fontsize=6, ncol=1, bbox_to_anchor=(0.2, 0.25), handlelength=5)
legend1.set_bbox_to_anchor((0.2, 0.25))
legend1.set_transform(fig_trans)
ax0.spines[['right', 'top','bottom']].set_visible(False)
ax0.set_xticks([])
ax0.text(15.1, 18, 'a)', fontsize=8)
 
ax1.set_ylim(3,1)
ax1.set_xlim(15,21)
ax1.set_ylabel('AMOC depth (km)',fontsize=8)
ax1.set_xticklabels([])
ax1.yaxis.set_ticks_position("left")
ax1.yaxis.set_label_position("left")
ax1.tick_params(axis='both', which='major', labelsize=8)
ax1.spines[['right', 'top','bottom']].set_visible(False)
ax1.set_xticks([])
ax1.text(15.1, 1.2, 'b)', fontsize=8)


ax2.set_ylim(150,250)
ax2.set_xlim(15,21)
ax2.set_ylabel('Atm. CO$_2$ (ppm)',fontsize=8)
ax2.yaxis.set_ticks_position("left")
ax2.yaxis.set_label_position("left")
ax2.tick_params(axis='both', which='major', labelsize=8)
ax2.set_xticklabels([])
ax2.set_xticks([])
ax2.spines[['right', 'top','bottom']].set_visible(False)
ax2.text(15.1, 244, 'c)', fontsize=8)
legend1 = ax2.legend(fontsize=6, ncol=1, bbox_to_anchor=(0.45, 0.8), handlelength=5)
legend1.set_bbox_to_anchor((0.45, 0.8))
legend1.set_transform(fig_trans)

ax3.set_xlim(15,21)
ax3.set_ylabel('Atm.$\;\delta^{13}C\;(^o/_{oo})$',fontsize=8)
ax3.set_xlabel('Time (ka BP)',fontsize=8)
ax3.yaxis.set_ticks_position("left")
ax3.yaxis.set_label_position("left")
ax3.tick_params(axis='both', which='major', labelsize=8)
ax3.spines[['right', 'top']].set_visible(False)
ax3.text(15.1, -6.45, 'd)', fontsize=8)

plt.savefig('fig2.pdf', format='pdf', dpi=5000, transparent=True)



