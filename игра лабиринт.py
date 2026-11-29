from random import *
#комнаты
def pusto():
    return 'Увы, в этой комнате ничего нет'
def cunduk1():
    
    
    a=['ak-47', 'm4a4','p90', 'mp7', 'p250', 'glock18']
    b= randint(0,5)
    
    return a[b]
def cunduk2():
    
    
    a=['шлем','бронежилет','боевая маска','военная куртка','маска для хэллоуина','футболка']
    b=randint(0,5)
    return a[b]
def cunduk3():
    
    
    a=['меч','нож','топор','копье','дубинка']
    b=randint(0,4)
    return a[b]
def monstr():
    print('Вы встретили монстра, сочуствую((')
def kluch():
    print('ПОЗДРАВЛЯЮ,вы нашли ключ, теперь вы можете открыть сундук')
    
labirint=[]
inventar=[]
zdorovie=100
razmer= int(input('введите размер поля'))
x=0
y=0
for с in range(razmer):
    a=['*']*razmer
    labirint.append(a)

labirint[0][0]='i'
for a in labirint:
    print(" ".join(a))
while True:
    
    
    n=0
    b=input('вы можете ходить вниз-вн  вверх-вв или влево-вл или вправо-вп')
    m1=[]
    m2=[]
    for l in range(razmer):
        m1+=labirint[x][0]
        m2 +=labirint[x][razmer-1]
        
    
    while 'i' in labirint[razmer-1] and b=='вн':
        n+=1
        print('вы не можете ходить вниз')
        b=input('сходите по-другому')
            
    while 'i' in labirint[0]  and b=='вв':
        n+=1
        print('вы  не можете ходить вверх')
        b=input('сходите по-другому')
            
          
    while 'i' in m1 and b=='вл':
        n+=1
        print('вы  не можете ходить влево')
        b=input('сходите по-другому')
           
    while 'i' in m2 and b=='вп':
        n+=1
        print('вы  не можете ходить вправо')
        b=input('сходите по-другому')
           
        
    if b=='вн' :
        y+=1
        
        labirint[y][x]='i'
    if b=='вв' :
        y-=1
        labirint[y][x]='i'
    if b=='вп' :
        x+=1
        labirint[y][x]='i'
    if b=='вл' :
        x-=1
        labirint[y][x]='i'
    
    print(labirint)
    for a in labirint:
        print(" ".join(a))
    l1,l2,l3,l4,l5,l6=0,1,2,3,4,5
    j=[l1,l2,l3,l4,l5,l6]
    g=randint(0,len(j)-1)
    print(j[g])
    k1,k2,k3,k4,k5,k6=0,0,0,0,0,0
    if j[g]==l1:
        pusto()
        k1+=1
    if j[g]==l2:
        print(inventar)
        print('ПОЗДРАВЛЯЮ, вы нашли сундук с огнестрельным оружием')
        if 'ключ' in inventar:
            mnenie1=input('вы хотите его открыть( да, нет)')
            if mnenie1=='да':
                print('Вы нашли:',cunduk1())
                
                inventar.append(cunduk1())
            
                
        else:
            print('увы у вас нет ключа,откроете в другой раз')
            
            
        
        k2+=1
    if j[g]==l3:
        print(inventar)
        print('ПОЗДРАВЛЯЮ, вы нашли сундук с амуницией')
        if 'ключ' in inventar:
            mnenie2=input('вы хотите его открыть( да, нет)')
            if mnenie2=='да':
                print('Вы нашли:',cunduk2())
                
                inventar.append(cunduk2())
        else:
            print('увы у вас нет ключа,откроете в другой раз')
       
        k3+=1
    if j[g]==l4:
        print(inventar)
        print('ПОЗДРАВЛЯЮ, вы нашли сундук с оружием ближнего боя')
        if 'ключ' in inventar:
            mnenie3=input('вы хотите его открыть( да, нет)')
            if mnenie3=='да':
                print('Вы нашли:',cunduk3())
                
                inventar.append(cunduk3())
        else:
            print('увы у вас нет ключа,откроете в другой раз')
        
    if j[g]==l5:
        monstr()
    if j[g]==l6:
        kluch()
        inventar.append('ключ')
        print(inventar)
    print(*inventar)
   

        
    
    
   


        
        



 

