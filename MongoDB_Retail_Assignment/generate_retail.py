import random,json,copy
from datetime import date,timedelta
from pathlib import Path
from collections import Counter
r=random.Random(42); root=Path(__file__).parent
cities=['Delhi','Mumbai','Pune','Bengaluru']; cats=['Electronics','Clothing','Grocery','Home']
c=[dict(customer_id=f'C{i:04}',name=f'Synthetic Customer {i}',city=r.choice(cities)) for i in range(1,2001)]
p=[dict(product_id=f'P{i:04}',name=f'Product {i}',category=r.choice(cats),price=r.randint(100,5000)) for i in range(1,501)]
o=[]
for i in range(1,12001):
 items=[dict(product_id=x['product_id'],quantity=r.randint(1,5),unit_price=x['price']) for x in r.sample(p,r.randint(1,4))]
 status=r.choice(['Delivered','Pending','Cancelled']); total=sum(x['quantity']*x['unit_price'] for x in items)
 o.append(dict(order_id=f'O{i:05}',customer_id=r.choice(c)['customer_id'],order_date=str(date(2025,1,1)+timedelta(days=r.randrange(365))),items=items,total=total,payment=dict(method=r.choice(['UPI','Card','Cash']),status={'Delivered':'Paid','Pending':'Pending','Cancelled':'Cancelled'}[status]),delivery=dict(status=status)))
raw=copy.deepcopy(o)
for i in range(10): raw[i].pop('customer_id')
for i in range(10,20): raw[i]['items'][0]['quantity']=str(raw[i]['items'][0]['quantity'])
for i in range(20,30): raw[i]['order_date']='2025-02-30'
for i in range(30,40): raw[i]['payment']['method']='upi '
for i in range(40,50): raw[i]['items'][0]['quantity']=-1
for i in range(50,60): raw[i]['items'][0]['product_id']='UNKNOWN'
raw+=copy.deepcopy(raw[100:120])
# Controlled repair: use the original synthetic generation ledger for unrecoverable values.
ledger={x['order_id']:x for x in o}; ids={x['product_id'] for x in p}; customers={x['customer_id'] for x in c}
def valid_date(s):
 try: return date.fromisoformat(s).year==2025
 except (ValueError,TypeError): return False
def audit(rows):
 return dict(duplicates=len(rows)-len({x['order_id'] for x in rows}),missing=sum('customer_id' not in x for x in rows),types=sum(any(type(y['quantity']) is not int for y in x['items']) for x in rows),dates=sum(not valid_date(x['order_date']) for x in rows),categories=sum(x['payment']['method'] not in ['UPI','Card','Cash'] for x in rows),ranges=sum(any(type(y['quantity']) is int and not 1<=y['quantity']<=5 for y in x['items']) for x in rows),references=sum((x.get('customer_id') is not None and x['customer_id'] not in customers) or any(y['product_id'] not in ids for y in x['items']) for x in rows))
clean=[]; seen=set()
for x in copy.deepcopy(raw):
 k=x['order_id']
 if k in seen: continue
 seen.add(k); source=ledger[k]
 x.setdefault('customer_id',source['customer_id'])
 if not valid_date(x['order_date']): x['order_date']=source['order_date']
 x['payment']['method']=x['payment']['method'].strip().upper() if x['payment']['method'].strip().upper()=='UPI' else x['payment']['method']
 for j,y in enumerate(x['items']):
  y['quantity']=int(y['quantity'])
  if not 1<=y['quantity']<=5: y['quantity']=source['items'][j]['quantity']
  if y['product_id'] not in ids: y['product_id']=source['items'][j]['product_id']
 x['total']=sum(y['quantity']*y['unit_price'] for y in x['items']); clean.append(x)
assert not any(audit(clean).values())
assert all(x['total']==sum(y['quantity']*y['unit_price'] for y in x['items']) for x in clean)
for name,rows in [('customers',c),('products',p),('orders_raw',raw),('orders',clean)]:
 with (root/f'{name}.json').open('w') as f: json.dump(rows,f,indent=2)
result=dict(before=audit(raw),after=audit(clean),delivered=sum(x['delivery']['status']=='Delivered' for x in clean),high_value=sum(x['total']>10000 for x in clean),revenue=sum(x['total'] for x in clean if x['delivery']['status']=='Delivered'),sample=clean[0])
(root/'audit.json').write_text(json.dumps(result,indent=2)); print(result)
