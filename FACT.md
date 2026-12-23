# Fact sheet (excluded from DataHub sync)
Print everything below with one paste, from the dataset folder:

```
python3 - <<'E'
import csv
L=lambda n:list(csv.DictReader(open('data/'+n))); Y=range(1961,2025)
W={(r['species'],int(r['year'])):r for r in L('world.csv')}; w=lambda s,y:int(W[s,y]['animals']); pp=lambda s,y:float(W[s,y]['animals_per_person'])
SP=[r['species'] for r in L('world.csv') if r['year']=='2024']
for s in SP: print(s,w(s,1961),w(s,2024),'x',round(w(s,2024)/w(s,1961),2),'share %',W[s,1961]['share_of_animals_percent'],W[s,2024]['share_of_animals_percent'],'per person',pp(s,1961),pp(s,2024),'most',max((w(s,y),y) for y in Y))
print('people',W['Pigs',1961]['people'],W['Pigs',2024]['people'],'x',round(int(W['Pigs',2024]['people'])/int(W['Pigs',1961]['people']),2))
print('years chickens fell:',[y for y in Y if y>1961 and w('Chickens',y)<w('Chickens',y-1)],'; per person fell:',[y for y in Y if y>1961 and pp('Chickens',y)<pp('Chickens',y-1)])
print('chickens a day 2024, million',round(w('Chickens',2024)/366e6,1),'; other land animals 1961, 2024',*(w('All land animals',y)-w('Chickens',y) for y in (1961,2024)))
print('people per head of cattle 1961, 2024',*(round(1/pp('Cattle',y),1) for y in (1961,2024)),'; per pig',*(round(1/pp('Pigs',y),1) for y in (1961,2024)))
C=L('countries.csv'); c={(r['country'],r['species'],int(r['year'])):(int(r['animals']),r['status']) for r in C if r['animals']}
for s in SP[1:]:
    t=sorted(((v[0],k[0],v[1]) for k,v in c.items() if k[1:]==(s,2024)),reverse=True); print(s,'2024:',[(n,p,st,round(100*n/w(s,2024),1)) for n,p,st in (t[:10] if s=='Chickens' else t[:3])],'top 3 %',round(100*sum(x[0] for x in t[:3])/w(s,2024),1),'top 10 %',round(100*sum(x[0] for x in t[:10])/w(s,2024),1))
for p in ('China, mainland','United States of America','Brazil','Indonesia','Myanmar'): print(p,'chickens',[(y,*c[p,'Chickens',y]) for y in (1961,1992,1993,1996,1997,2016,2017,2018,2024)])
print('China pigs',[(y,*c['China, mainland','Pigs',y]) for y in range(2014,2025)]); print('China ducks, geese official years',{s:[y for y in Y if c.get(('China, mainland',s,y),(0,''))[1]=='official'] for s in ('Chickens','Ducks','Geese')})
print('India cattle with a figure:',[y for y in Y if ('India','Cattle',y) in c][-1:],'last',c['India','Cattle',1986])
from collections import Counter
r24=[r for r in C if r['year']=='2024' and r['animals'] and r['type']=='country']; n=Counter(r['status'] for r in r24); print('2024 country rows',len(r24),n,'official %',round(100*n['official']/len(r24)),'; official % of chickens',round(100*sum(v[0] for k,v in c.items() if k[1:]==('Chickens',2024) and v[1]=='official')/w('Chickens',2024)))
print('rise 2016-17, chickens: world, Indonesia',w('Chickens',2017)-w('Chickens',2016),c['Indonesia','Chickens',2017][0]-c['Indonesia','Chickens',2016][0],'; Brazil 2024',c['Brazil','Chickens',2024][0])
print('world pigs 2018-2021',[w('Pigs',y) for y in range(2018,2022)])
q=lambda p,y:c[p,'Cattle',y]; i61=q('India',1961)[0]
print('cattle: India 1961',q('India',1961),'; world rise %',round(100*(w('Cattle',2024)/w('Cattle',1961)-1),1),'without India in either year',round(100*(w('Cattle',2024)/(w('Cattle',1961)-i61)-1),1),'; Brazil 2019, 2020',q('Brazil',2019),q('Brazil',2020),'world 2019, 2020',w('Cattle',2019),w('Cattle',2020))
print('pigs 2018 to 2020: world',w('Pigs',2020)-w('Pigs',2018),'China',c['China, mainland','Pigs',2020][0]-c['China, mainland','Pigs',2018][0])
print('last year with a row',{(p,s):max(y for a,b,y in c if (a,b)==(p,s)) for p,s in (('Austria','Chickens'),('Slovakia','Chickens'),('Italy','Rabbits and hares'))})
print('countries and territories',len({r['country'] for r in C if r['type']=='country'}),'; species',len(SP)-1)
print('gap, world less countries 2024 %',{s:round(100*(1-sum(v[0] for k,v in c.items() if k[1:]==(s,2024))/w(s,2024)),1) for s in SP[1:]})
E
```

Printed on 23 December 2026:

```
All land animals 8359806552 87896729120 x 10.51 share % 100.000 100.000 per person 2.72762 10.76906 most (87896729120, 2024)
Chickens 6577111000 78533923000 x 11.94 share % 78.675 89.348 per person 2.14597 9.62193 most (78533923000, 2024)
Ducks 226713000 4227882000 x 18.65 share % 2.712 4.810 per person 0.07397 0.518 most (4227882000, 2024)
Pigs 376334202 1493796985 x 3.97 share % 4.502 1.699 per person 0.12279 0.18302 most (1513463182, 2023)
Geese 44488000 803201000 x 18.05 share % 0.532 0.914 per person 0.01452 0.09841 most (803201000, 2024)
Sheep 330835564 703861354 x 2.13 share % 3.957 0.801 per person 0.10794 0.08624 most (713905326, 2023)
Rabbits and hares 271336000 604235000 x 2.23 share % 3.246 0.687 per person 0.08853 0.07403 most (893544000, 2015)
Goats 102891045 563722557 x 5.48 share % 1.231 0.641 per person 0.03357 0.06907 most (565352521, 2023)
Turkeys 141620000 504128000 x 3.56 share % 1.694 0.574 per person 0.04621 0.06177 most (652114000, 2002)
Cattle 172941542 304744668 x 1.76 share % 2.069 0.347 per person 0.05643 0.03734 most (304744668, 2024)
Other rodents 79118000 69257000 x 0.88 share % 0.946 0.079 per person 0.02581 0.00849 most (84720000, 1997)
Other birds 23890000 49433000 x 2.07 share % 0.286 0.056 per person 0.00779 0.00606 most (60355000, 2013)
Buffaloes 7743998 29040868 x 3.75 share % 0.093 0.033 per person 0.00253 0.00356 most (29040868, 2024)
Horses 3070964 4451641 x 1.45 share % 0.037 0.005 per person 0.001 0.00055 most (4956383, 2001)
Camels 644359 3123404 x 4.85 share % 0.008 0.004 per person 0.00021 0.00038 most (3131127, 2023)
Llamas and alpacas 753678 972619 x 1.29 share % 0.009 0.001 per person 0.00025 0.00012 most (973703, 2023)
Donkeys 245200 873452 x 3.56 share % 0.003 0.001 per person 8e-05 0.00011 most (2685700, 2011)
Mules 70000 82572 x 1.18 share % 0.001 0.000 per person 2e-05 1e-05 most (739000, 1998)
people 3064868758 8161972077 x 2.66
years chickens fell: [] ; per person fell: [1966, 1975, 1989]
chickens a day 2024, million 214.6 ; other land animals 1961, 2024 1782695552 9362806120
people per head of cattle 1961, 2024 17.7 26.8 ; per pig 8.1 5.5
Chickens 2024: [(11865177000, 'China, mainland', 'imputed', 15.1), (9574243000, 'United States of America', 'official', 12.2), (6488695000, 'Brazil', 'official', 8.3), (4891522000, 'Indonesia', 'imputed', 6.2), (3354970000, 'India', 'official', 4.3), (2639286000, 'Russian Federation', 'imputed', 3.4), (2133747000, 'Mexico', 'official', 2.7), (2013890000, 'Pakistan', 'official', 2.6), (1879358000, 'Iran (Islamic Republic of)', 'estimated', 2.4), (1764880000, 'Egypt', 'estimated', 2.2)] top 3 % 35.6 top 10 % 59.3
Ducks 2024: [(3486423000, 'China, mainland', 'imputed', 82.5), (137235000, 'Viet Nam', 'estimated', 3.2), (66165000, 'Bangladesh', 'imputed', 1.6)] top 3 % 87.3 top 10 % 94.1
Pigs 2024: [(702560000, 'China, mainland', 'official', 47.0), (129744400, 'United States of America', 'official', 8.7), (58178709, 'Brazil', 'official', 3.9)] top 3 % 59.6 top 10 % 77.6
Geese 2024: [(766139000, 'China, mainland', 'imputed', 95.4), (5643000, 'Myanmar', 'imputed', 0.7), (4243000, 'Madagascar', 'imputed', 0.5)] top 3 % 96.6 top 10 % 98.2
Sheep 2024: [(199559239, 'China, mainland', 'imputed', 28.4), (89840820, 'India', 'imputed', 12.8), (38173400, 'Australia', 'official', 5.4)] top 3 % 46.5 top 10 % 64.7
Rabbits and hares 2024: [(303597000, 'China, mainland', 'estimated', 50.2), (120933000, "Democratic People's Republic of Korea", 'imputed', 20.0), (42221000, 'Egypt', 'imputed', 7.0)] top 3 % 77.2 top 10 % 91.2
Goats 2024: [(147861869, 'India', 'imputed', 26.2), (141503201, 'China, mainland', 'imputed', 25.1), (47913000, 'Pakistan', 'official', 8.5)] top 3 % 59.8 top 10 % 77.9
Turkeys 2024: [(196149000, 'United States of America', 'official', 38.9), (34591000, 'Poland', 'official', 6.9), (29803000, 'Germany', 'official', 5.9)] top 3 % 51.7 top 10 % 81.8
Cattle 2024: [(45888300, 'China, mainland', 'estimated', 15.1), (39689184, 'Brazil', 'official', 13.0), (32155400, 'United States of America', 'official', 10.6)] top 3 % 38.6 top 10 % 58.6
Other rodents 2024: [(51739000, 'Peru', 'imputed', 74.7), (17518000, 'Bolivia (Plurinational State of)', 'imputed', 25.3)] top 3 % 100.0 top 10 % 100.0
Other birds 2024: [(44743000, 'Egypt', 'imputed', 90.5), (3841000, 'Saudi Arabia', 'estimated', 7.8), (473000, 'Syrian Arab Republic', 'estimated', 1.0)] top 3 % 99.2 top 10 % 100.0
Buffaloes 2024: [(11951680, 'India', 'imputed', 41.2), (8856000, 'Pakistan', 'official', 30.5), (5098700, 'China, mainland', 'estimated', 17.6)] top 3 % 89.2 top 10 % 97.7
Horses 2024: [(949748, 'Kazakhstan', 'official', 21.3), (948414, 'China, mainland', 'estimated', 21.3), (548184, 'Mexico', 'imputed', 12.3)] top 3 % 55.0 top 10 % 86.7
Camels 2024: [(540226, 'Sudan', 'imputed', 17.3), (500657, 'Saudi Arabia', 'estimated', 16.0), (293250, 'Somalia', 'estimated', 9.4)] top 3 % 42.7 top 10 % 81.3
Llamas and alpacas 2024: [(596861, 'Peru', 'official', 61.4), (375758, 'Bolivia (Plurinational State of)', 'imputed', 38.6)] top 3 % 100.0 top 10 % 100.0
Donkeys 2024: [(542838, 'China, mainland', 'estimated', 62.1), (150207, 'Niger', 'estimated', 17.2), (65597, 'Mali', 'imputed', 7.5)] top 3 % 86.9 top 10 % 99.7
Mules 2024: [(78633, 'China, mainland', 'estimated', 95.2), (258, 'Argentina', 'official', 0.3)] top 3 % 95.5 top 10 % 95.5
China, mainland chickens [(1961, 445000000, 'estimated'), (1992, 2380000000, 'official'), (1993, 3093000000, 'estimated'), (1996, 4150000000, 'estimated'), (1997, 5070000000, 'estimated'), (2016, 9524900000, 'estimated'), (2017, 9925259000, 'imputed'), (2018, 10622255000, 'imputed'), (2024, 11865177000, 'imputed')]
United States of America chickens [(1961, 2264086000, 'unofficial'), (1992, 6602337000, 'official'), (1993, 6856901000, 'official'), (1996, 7699858000, 'official'), (1997, 7903539000, 'official'), (2016, 8908986000, 'official'), (2017, 9050702000, 'official'), (2018, 9160910000, 'official'), (2024, 9574243000, 'official')]
Brazil chickens [(1961, 122770000, 'estimated'), (1992, 2140000000, 'estimated'), (1993, 2328000000, 'estimated'), (1996, 3000000000, 'estimated'), (1997, 2837500000, 'official'), (2016, 5860316000, 'official'), (2017, 5842721000, 'official'), (2018, 5698494000, 'official'), (2024, 6488695000, 'official')]
Indonesia chickens [(1961, 65000000, 'estimated'), (1992, 794100000, 'estimated'), (1993, 859500000, 'estimated'), (1996, 1158200000, 'estimated'), (1997, 1097800000, 'estimated'), (2016, 2763245000, 'imputed'), (2017, 4544461000, 'imputed'), (2018, 4826187000, 'imputed'), (2024, 4891522000, 'imputed')]
Myanmar chickens [(1961, 13321000, 'official'), (1992, 74420000, 'estimated'), (1993, 79910000, 'estimated'), (1996, 113306000, 'official'), (1997, 123725000, 'official'), (2016, 1170000000, 'estimated'), (2017, 1150000000, 'estimated'), (2018, 366235000, 'estimated'), (2024, 526303000, 'estimated')]
China pigs [(2014, 735104000, 'official'), (2015, 724156000, 'official'), (2016, 700739000, 'official'), (2017, 702020830, 'official'), (2018, 693823550, 'official'), (2019, 544192108, 'official'), (2020, 527040000, 'official'), (2021, 671280000, 'official'), (2022, 699950000, 'official'), (2023, 726620000, 'official'), (2024, 702560000, 'official')]
China ducks, geese official years {'Chickens': [1991, 1992], 'Ducks': [1991, 1992], 'Geese': [1991, 1992]}
India cattle with a figure: [1990] last (10310000, 'unofficial')
2024 country rows 1251 Counter({'imputed': 500, 'official': 401, 'estimated': 348, 'unofficial': 2}) official % 32 ; official % of chickens 50
rise 2016-17, chickens: world, Indonesia 3220754000 1781216000 ; Brazil 2024 6488695000
world pigs 2018-2021 [1476565156, 1332579293, 1319184248, 1472869881]
cattle: India 1961 (6321000, 'estimated') ; world rise % 76.2 without India in either year 82.9 ; Brazil 2019, 2020 (40650000, 'unofficial') (29887036, 'official') world 2019, 2020 298711710 285721360
pigs 2018 to 2020: world -157380908 China -166783550
last year with a row {('Austria', 'Chickens'): 2021, ('Slovakia', 'Chickens'): 2019, ('Italy', 'Rabbits and hares'): 2023}
countries and territories 200 ; species 17
gap, world less countries 2024 % {'Chickens': 0.3, 'Ducks': 0.2, 'Pigs': 0.0, 'Geese': 1.4, 'Sheep': 0.0, 'Rabbits and hares': 5.0, 'Goats': 0.0, 'Turkeys': 0.6, 'Cattle': 0.3, 'Other rodents': 0.0, 'Other birds': 0.0, 'Buffaloes': 0.0, 'Horses': 1.7, 'Camels': -0.0, 'Llamas and alpacas': 0.0, 'Donkeys': 0.3, 'Mules': 4.5}
```

Shares of the world are of FAO's world total. "Alive" and "per person" use the UN's mid-year population for 2024, 8.16 billion.

Not from the data: the African swine fever outbreak in China is from USDA's Economic Research Service, https://ers.usda.gov/publications/107924 . That animals are counted "within national boundaries, irrespective of their origin" is from FAO's method note, https://files-faostat.fao.org/production/QCL/QCL_methodology_e.pdf . That male chicks and fish are left out follows from what the table counts: 17 kinds of land animal slaughtered for meat.

Beef per person and carcass weight are from the same FAO file, items the dataset leaves out (world, "Meat of cattle with the bone", elements Production and Yield/Carcass Weight): 27,682,042 tonnes in 1961 and 69,749,016 in 2024, or 9.03 and 8.55 kg per person with the population above; 160 and 229 kg per carcass. This is meat produced, not eaten.
