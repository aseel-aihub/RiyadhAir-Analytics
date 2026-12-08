# Riyadh Air — independent educational analytics scenario
from pathlib import Path
import json
import pandas as pd
import numpy as np
import plotly.express as px
from plotly.offline import get_plotlyjs
import base64

# البيانات الأصلية الثابتة من التمرين
weekly_prices = {'Riyadh': [280, 260, 310, 290, 270, 320, 300, 285, 330, 310, 295, 340],
 'Jeddah': [320, 350, 310, 340, 360, 330, 370, 345, 390, 360, 380, 410],
 'Dammam': [220, 240, 210, 250, 230, 260, 245, 225, 270, 255, 280, 265],
 'Abha': [270, 290, 260, 310, 280, 320, 300, 340, 315, 350, 330, 370],
 'AlUla': [450, 420, 480, 460, 500, 470, 520, 490, 550, 530, 510, 580]}

weekly_purchases = {'Riyadh': [620, 680, 710, 650, 740, 780, 720, 810, 850, 790, 880, 910],
 'Jeddah': [750, 810, 790, 850, 890, 920, 880, 950, 980, 1020, 990, 1080],
 'Dammam': [340, 380, 410, 390, 420, 460, 440, 480, 510, 490, 520, 550],
 'Abha': [260, 290, 310, 280, 340, 370, 350, 390, 420, 460, 440, 480],
 'AlUla': [150, 180, 210, 190, 230, 250, 240, 280, 300, 290, 320, 340]}

weekly_visitors = {'Riyadh': [850, 920, 980, 900, 1010, 1080, 990, 1120, 1180, 1100, 1210, 1260],
 'Jeddah': [1050, 1120, 1090, 1180, 1240, 1280, 1210, 1350, 1390, 1450, 1400, 1520],
 'Dammam': [480, 520, 560, 540, 590, 630, 610, 670, 710, 690, 740, 780],
 'Abha': [390, 420, 450, 410, 490, 530, 510, 570, 610, 650, 630, 690],
 'AlUla': [220, 260, 300, 280, 340, 370, 350, 410, 450, 430, 480, 510]}

weekly_satisfaction = {'Riyadh': [4.2, 4.3, 4.1, 4.4, 4.3, 4.2, 4.5, 4.3, 4.4, 4.2, 4.5, 4.3],
 'Jeddah': [4.4, 4.3, 4.5, 4.2, 4.4, 4.6, 4.3, 4.5, 4.2, 4.6, 4.4, 4.5],
 'Dammam': [4.1, 4.2, 4.0, 4.3, 4.2, 4.1, 4.4, 4.2, 4.3, 4.1, 4.2, 4.3],
 'Abha': [4.3, 4.4, 4.2, 4.5, 4.3, 4.6, 4.4, 4.2, 4.5, 4.3, 4.6, 4.4],
 'AlUla': [4.5, 4.6, 4.3, 4.5, 4.4, 4.7, 4.3, 4.6, 4.4, 4.5, 4.7, 4.4]}

complaints = {'Riyadh': 85, 'Jeddah': 132, 'Dammam': 48, 'Abha': 92, 'AlUla': 76}

complaint_types = {'High Ticket Price': 28,
 'Booking Problems': 19,
 'Flight Changes': 14,
 'Refund Delays': None,
 'Customer Service': None}

monthly_arrivals = {'Riyadh': [4800, 5200, 5400, 5000, 4700, 4200, 4000, 4300, 5100, 6500, 7600, 8200],
 'Jeddah': [5600, 5800, 6200, 6800, 7100, 7800, 8500, 8100, 6900, 6500, 6100, 6400],
 'Dammam': [2800, 2900, 3100, 3300, 3500, 3700, 3900, 3800, 3400, 3200, 3000, 3100],
 'Abha': [1200, 1300, 1600, 1900, 2400, 3200, 4300, 4100, 2900, 2100, 1700, 1400],
 'AlUla': [2100, 2400, 2200, 1800, 1400, 1000, 900, 1100, 1600, 2600, 3300, 3800]}

monthly_visitors_2023 = [12500, 13200, 14600, 15800, 13900, 16700, 19400, 18600, 15100, 17800, 20500, 23100]

monthly_visitors_2024 = [13900, 14700, 16300, 17400, 15200, 18200, 21300, 20200, 16600, 19600, 22900, 25700]

monthly_visitors_2025 = [15400, 17500, 18200, 18900, 16800, 20100, 23900, 22100, 18500, 24500, 26300, 29800]

scores_2024 = [4.3, 4.5, 3.8, 4.0, 4.6]

scores_2025 = [4.4, 4.6, 3.9, 4.1, 4.7]

respondents_2024 = [800, 1200, 200, 300, 1000]

respondents_2025 = [500, 600, 1500, 1400, 400]

# إعداد البيانات ودمجها
cities = list(weekly_prices)
colors = dict(zip(cities, ['#0072B2','#009E73','#E69F00','#CC79A7','#D55E00']))
months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
dates = pd.date_range('2025-01-06', periods=12, freq='W-MON')
tickets = pd.DataFrame([{'date':d.strftime('%Y-%m-%d'),'city':c,'ticket_purchases':weekly_purchases[c][i],'ticket_price_sar':weekly_prices[c][i]} for c in cities for i,d in enumerate(dates)])
tourism = pd.DataFrame([{'date':d.strftime('%Y-%m-%d'),'city':c,'visitors':weekly_visitors[c][i],'satisfaction':weekly_satisfaction[c][i]} for c in cities for i,d in enumerate(dates)])
joined = tickets.merge(tourism,on=['date','city'],how='left',validate='one_to_one',indicator=True)
quality = {'Ticket records':len(tickets),'Tourism records':len(tourism),'Joined records':len(joined),'Unique keys':len(joined.drop_duplicates(['date','city'])),'Duplicate keys':int(joined.duplicated(['date','city']).sum()),'Missing values':int(joined.isna().sum().sum()),'Unmatched records':int((joined['_merge']!='both').sum()),'Invalid values':int((~joined.satisfaction.between(1,5)|(joined.ticket_price_sar<=0)|(joined.ticket_purchases<0)|(joined.visitors<0)).sum())}
assert len(joined)==60 and all(quality[k]==0 for k in ['Duplicate keys','Missing values','Unmatched records','Invalid values'])
core=joined.drop(columns='_merge')
# الحسابات المرجعية للتحقق من نتائج المتصفح

def metrics(data):
    total=int(data.ticket_purchases.sum())
    return {'purchases':total,'visits':int(data.visitors.sum()),'price':float((data.ticket_price_sar*data.ticket_purchases).sum()/total) if total else None,'satisfaction':float(data.satisfaction.mean()) if len(data) else None}

def corr(data, target):
    if len(data)<3 or data.ticket_price_sar.nunique()<2 or data[target].nunique()<2: return None
    return float(data.ticket_price_sar.corr(data[target]))

city_metrics={c:metrics(core[core.city==c]) for c in cities}
complaint_data=pd.DataFrame([{'city':c,'complaints':complaints[c],'visitors':city_metrics[c]['visits']} for c in cities])
complaint_data['rate']=complaint_data.complaints/complaint_data.visitors*1000
# نشر الفئات المؤهلة فقط؛ القيم المحجوبة لا تحفظ في المستودع العام
min_complaints, min_visitors = 10, 1000
allowed_types={k:v if v is not None and v>=min_complaints and city_metrics['AlUla']['visits']>=min_visitors else None for k,v in complaint_types.items()}
published_types=pd.DataFrame([{'complaint_type':k,'complaints':v,'visitors':city_metrics['AlUla']['visits'],'rate':v/city_metrics['AlUla']['visits']*1000 if v is not None else None,'status':'Published' if v is not None else 'Withheld'} for k,v in allowed_types.items()])
monthly_data=pd.DataFrame([{'city':c,'month':m,'month_number':i+1,'visitors':monthly_arrivals[c][i]} for c in cities for i,m in enumerate(months)])
historical=pd.DataFrame([{'year':year,'month':m,'month_number':i+1,'date':f'{year}-{i+1:02d}-01','visitors':values[i]} for year,values in [(2023,monthly_visitors_2023),(2024,monthly_visitors_2024),(2025,monthly_visitors_2025)] for i,m in enumerate(months)])
historical['baseline']=[monthly_visitors_2023[i-1]*1.1**(y-2023) for y,i in zip(historical.year,historical.month_number)]
historical['year_growth']=historical.visitors.pct_change(12)*100
historical['excess']=(historical.visitors/historical.baseline-1)*100
historical['seasonal_index']=historical.visitors/ historical.groupby('year').visitors.transform('mean')
annual=pd.DataFrame([{'city':c,'year':y,'satisfaction':s[i],'respondents':r[i]} for y,s,r in [(2024,scores_2024,respondents_2024),(2025,scores_2025,respondents_2025)] for i,c in enumerate(cities)])
annual_overall={str(y):float(np.average(g.satisfaction,weights=g.respondents)) for y,g in annual.groupby('year')}
reference={'overall':metrics(core),'cities':city_metrics,'correlations':{'ticket_purchases':corr(core,'ticket_purchases'),'satisfaction':corr(core,'satisfaction')},'complaints':int(complaint_data.complaints.sum()),'complaint_rate':float(complaint_data.complaints.sum()/complaint_data.visitors.sum()*1000),'annual_totals':historical.groupby('year').visitors.sum().to_dict(),'annual_satisfaction':annual_overall}

# الرسومات التدريبية المختارة — تستخدم Plotly Express فقط
# هذه الدالة للنسخة التعليمية؛ الموقع يطبق الفلاتر في المتصفح.
def training_figures():
    figures=[]
    city_frame=pd.DataFrame([{'city':c,**m} for c,m in city_metrics.items()])
    for key,label in [('purchases','Ticket purchases'),('price','Weighted average ticket price (SAR)'),('satisfaction','Mean weekly satisfaction / 5')]:
        f=px.bar(city_frame.sort_values(key),x=key,y='city',orientation='h',color='city',color_discrete_map=colors,title=label,labels={key:label,'city':'Destination'})
        f.update_layout(showlegend=False);f.update_xaxes(rangemode='tozero');figures.append(f)
    # السؤالان الرابع والخامس + الشفافية
    for target,label in [('ticket_purchases','Ticket purchases'),('satisfaction','Satisfaction / 5')]:
        f=px.scatter(core,x='ticket_price_sar',y=target,color='city',color_discrete_map=colors,opacity=.65,hover_data=['date','visitors'],title=f'Price vs {label} | Pearson r = {corr(core,target):.3f}',labels={'ticket_price_sar':'Average price (SAR)',target:label,'city':'Destination'})
        figures.append(f)
    # توزيع متوسطات الأسعار والربيعات
    f=px.histogram(core,x='ticket_price_sar',color='city',color_discrete_map=colors,barmode='overlay',opacity=.6,title='Weekly average ticket price distribution');f.update_traces(xbins=dict(start=200,end=700,size=100));figures.append(f)
    figures.append(px.box(core,x='city',y='ticket_price_sar',color='city',color_discrete_map=colors,title='Price variability by destination'))
    prices=core.groupby('city',as_index=False).ticket_price_sar.mean()
    f=px.bar(prices,x='city',y='ticket_price_sar',color='city',color_discrete_map=colors,title='Mean weekly prices, with mean and median reference lines');f.add_hline(y=core.ticket_price_sar.mean(),line_color='#D55E00',annotation_text='Mean');f.add_hline(y=core.ticket_price_sar.median(),line_color='#009E73',annotation_text='Median',line_dash='dot');figures.append(f)
    # تأثير التجميع الزمني على الارتباط
    agg=core.assign(ticket_value=core.ticket_price_sar*core.ticket_purchases,date=pd.to_datetime(core.date))
    weekly=agg.groupby('date').agg(ticket_purchases=('ticket_purchases','sum'),ticket_value=('ticket_value','sum'),satisfaction=('satisfaction','mean'))
    monthly=weekly.resample('MS').agg(ticket_purchases=('ticket_purchases','sum'),ticket_value=('ticket_value','sum'),satisfaction=('satisfaction','mean'))
    for g in (weekly,monthly):g['ticket_price_sar']=g.ticket_value/g.ticket_purchases
    comparison=pd.DataFrame({'level':['City-week','Weekly','Monthly'],'r':[corr(g,'ticket_purchases') for g in (core,weekly,monthly)],'n':[len(core),len(weekly),len(monthly)]})
    f=px.bar(comparison,x='level',y='r',hover_data=['n'],title='Price and purchase correlation before and after aggregation');f.update_yaxes(range=[-1.1,1.1]);figures.append(f)
    # الشكاوى: العدد والمعدل
    complaint_long=complaint_data.melt(id_vars=['city','visitors'],value_vars=['complaints','rate'],var_name='metric',value_name='value')
    f=px.bar(complaint_long,x='city',y='value',color='city',color_discrete_map=colors,facet_col='metric',title='Complaint counts and rates per 1,000 visits');f.update_yaxes(matches=None,showticklabels=True,rangemode='tozero');figures.append(f)
    figures.append(px.bar(published_types[published_types.status=='Published'].sort_values('rate'),x='rate',y='complaint_type',orientation='h',title='AlUla: published complaint rates per 1,000 visits'))
    # الموسمية والنمو في السيناريو المستقل
    historical_plot=historical.assign(year=historical.year.astype(str))
    figures.append(px.line(historical_plot,x='month',y='visitors',color='year',markers=True,category_orders={'month':months},title='Historical monthly tourism scenario'))
    annual_totals=historical.groupby('year',as_index=False).visitors.sum();annual_totals['year']=annual_totals.year.astype(str)
    figures.append(px.bar(annual_totals,x='year',y='visitors',title='Annual tourist visits — aggregate scenario'))
    base=historical[historical.year==2023];f=px.bar(base,x='month',y='seasonal_index',title='Seasonal index — 2023');f.add_hline(y=1,line_dash='dash');figures.append(f)
    f=px.line(historical,x='date',y=['visitors','baseline'],title='Scenario visits vs expected baseline',hover_data=['year_growth','excess']);high=historical[historical.excess>10];f.add_scatter(x=high.date,y=high.visitors,mode='markers',name='Above +10%',marker=dict(color='#D55E00',size=10));figures.append(f)
    # الرسم المجموع والمقاييس الموحدة والمستقلة
    f=px.line(monthly_data,x='month',y='visitors',color='city',color_discrete_map=colors,markers=True,category_orders={'month':months},title='Monthly destination trends — independent scenario');f.update_yaxes(range=[0,9000]);figures.append(f)
    f=px.line(monthly_data,x='month',y='visitors',color='city',color_discrete_map=colors,facet_col='city',facet_col_wrap=3,markers=True,category_orders={'month':months},title='Destination trends — shared scales');f.update_yaxes(range=[0,9000],showticklabels=True);f.update_layout(showlegend=False,height=600);figures.append(f)
    f=px.line(monthly_data,x='month',y='visitors',color='city',color_discrete_map=colors,facet_col='city',facet_col_wrap=3,markers=True,category_orders={'month':months},title='Destination trends — free scales');f.update_yaxes(matches=None,rangemode='tozero',showticklabels=True);f.update_layout(showlegend=False,height=600);figures.append(f)
    # مفارقة سيمبسون: متوسط مرجح بأعداد المشاركين
    annual_plot=pd.concat([annual,pd.DataFrame([{'city':'Overall','year':int(y),'satisfaction':v,'respondents':int(annual[annual.year==int(y)].respondents.sum())} for y,v in annual_overall.items()])],ignore_index=True);annual_plot['year']=annual_plot.year.astype(str)
    f=px.bar(annual_plot,x='city',y='satisfaction',color='year',barmode='group',hover_data=['respondents'],title='Annual satisfaction reversal — weighted overall');f.update_yaxes(range=[0,5.5]);figures.append(f)
    # فحص جودة البيانات
    q=pd.DataFrame({'metric':list(quality),'count':list(quality.values())});figures.append(px.bar(q,x='count',y='metric',orientation='h',title='Data quality — full dataset'))
    for f in figures:f.update_layout(template='plotly_white',margin=dict(l=60,r=25,t=65,b=60))
    return figures

# إنشاء ملفات الموقع والبيانات

def build(root=Path(__file__).resolve().parent):
    root=Path(root)
    datasets={'ticket_sales':tickets,'tourism_satisfaction':tourism,'joined_dataset':core,'tourist_complaints':complaint_data,'published_complaint_types':published_types,'monthly_destination_arrivals':monthly_data,'historical_tourism':historical,'annual_satisfaction':annual}
    (root/'data').mkdir(exist_ok=True)
    (root/'docs/assets').mkdir(parents=True,exist_ok=True)
    for name, frame in datasets.items():
        frame.to_csv(root/'data'/f'{name}.csv',index=False)
    payload={name:json.loads(frame.to_json(orient='records')) for name,frame in datasets.items()}
    payload.update({'cities':cities,'colors':colors,'months':months,'quality':quality,'reference':reference})
    # تضمين البيانات في ملف JS محلي لتعمل الصفحة حتى عند فتحها مباشرة
    (root/'docs/assets/dashboard-data.js').write_text('window.DASHBOARD_DATA = '+json.dumps(payload,ensure_ascii=False,allow_nan=False)+';\n',encoding='utf-8')
    (root/'docs/assets/dashboard-data.json').write_text(json.dumps(payload,ensure_ascii=False,allow_nan=False,indent=2),encoding='utf-8')
    (root/'docs/assets/plotly.min.js').write_text(get_plotlyjs(),encoding='utf-8')
    (root/'docs/.nojekyll').touch()
    # نسخة مستقلة قابلة للفتح في المتصفح دون سيرفر
    html=(root/'docs/index.html').read_text(encoding='utf-8')
    html=html.replace('<link rel="stylesheet" href="assets/dashboard.css">','<style>'+(root/'docs/assets/dashboard.css').read_text(encoding='utf-8')+'</style>')
    icon='data:image/svg+xml;base64,'+base64.b64encode((root/'docs/assets/project-icon.svg').read_bytes()).decode()
    html=html.replace('assets/project-icon.svg',icon)
    for name in ['plotly.min.js','dashboard-data.js','dashboard.js']:
        tag=f'<script defer src="assets/{name}"></script>'
        html=html.replace(tag,'')
    scripts=''.join('<script>'+(root/'docs/assets'/name).read_text(encoding='utf-8')+'</script>' for name in ['plotly.min.js','dashboard-data.js','dashboard.js'])
    html=html.replace('</body>',scripts+'</body>')
    (root/'dashboard.html').write_text(html,encoding='utf-8')
    # ملف Colab: خلية رئيسية واحدة، دون HTML أو widgets
    source=Path(__file__).read_text(encoding='utf-8').split('# إنشاء ملفات الموقع والبيانات')[0]
    source=source.replace('from pathlib import Path\n','').replace('import json\n','').replace('from plotly.offline import get_plotlyjs\n','').replace('import base64\n','')
    source+='\n# عرض الرسومات التفاعلية فقط\nimport plotly.io as pio\npio.renderers.default = "colab"\nfor fig in training_figures():\n    fig.show()\n'
    notebook={'cells':[{'cell_type':'markdown','metadata':{},'source':['# Riyadh Air Analytics — educational lab notebook\n','Fixed illustrative datasets; no official airline records. Run the single code cell.']},{'cell_type':'code','execution_count':None,'metadata':{},'outputs':[],'source':source.splitlines(keepends=True)}],'metadata':{'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}},'nbformat':4,'nbformat_minor':4}
    (root/'notebooks').mkdir(exist_ok=True)
    (root/'notebooks/Riyadh_Air_Analytics.ipynb').write_text(json.dumps(notebook,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(reference,indent=2))
    print('Dashboard ready: docs/index.html')

if __name__=='__main__':
    build()
