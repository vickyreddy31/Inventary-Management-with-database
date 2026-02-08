import mysql.connector as db
con=db.connect(user='root',password='vicky@63',host='localhost',database='sql_project')
cur=con.cursor()
username='vickyreddy'
password=123456
user=input('enter the username:')
pin=int(input('enter the  password:'))
def owner():
    cur.execute('select * from inventary')
    data=cur.fetchall()
    colums=[col[0] for col in cur.description]
    print(' | '.join(colums))
    print('-'*60)
    for row in data:
        print(' | '.join(str(i) for i in row))
owner()
running=True
if user==username and pin==password:
    while running:
        are_you=input('who are you...?(owner/custmer):')
        if are_you=='owner':
              cur.execute('''select * from inventary''')
              cur.fetchall()
              cur.execute("DESCRIBE inventary")
              rows=cur.fetchall()
              print(rows)
              while True:
                  print('1.add')
                  print('2.remove')
                  print('3.update')
                  print('4.inventry')
                  print('5.report')
                  print('6.itemzed profit')
                  print('7.exit')
                  ask=input('what wants to do(1/2/3/4/5/6/7):')
                  if ask== '1':
                      s_no=int(input('enter a s_no:'))
                      veg_name=input('enter an vegtable:')
                      veg_price=int(input('enter price of veg_name:'))
                      quantity=int(input('enter the quantity:'))
                      acutal_price=int(input('enter actual price:'))
                      cur.execute(''' insert into inventary values(%s,%s,%s,%s,%s)''',[s_no,veg_name,veg_price,quantity,acutal_price])
                      data=cur.fetchall()
                      con.commit()
                      print(data)
                      owner()
                
                  elif ask=='2':
                         q=input('enter what item wants to remove:')
                         cur.execute('''select count(*) from inventary where veg_name=%s''',[q])
                         w=cur.fetchone()[0]
                         if w>0:
                             cur.execute('''delete from inventary where veg_name=%s''',[q])
                             y=cur.fetchone()
                             con.commit()
                             owner()
                
                  elif ask=='3':
                      what=input('enter what do you wants to update(quantity/veg_price):')
                      if what=='quantity':
                          q=input('enter what item wants to update :')
                          cur.execute('''select count(*) from inventary where veg_name=%s''',[q])
                          w=cur.fetchone()[0]
                          if w >0:
                              z=int(input('enter how much wants to update:'))
                              cur.execute('''update inventary set quantity=%s where veg_name=%s''',[z,q])
                              r=cur.fetchall()
                              owner()
                          else:
                              print('the item is not exists in table')
                      else:
                          q=input('enter what item price wants to update:')
                          cur.execute('''select count(*) from inventary where veg_name=%s''',[q])
                          w=cur.fetchone()[0]
                          if w >0:
                              z=int(input('enter how much wats to update:'))
                              cur.execute('''update inventary set veg_price=%s where veg_name=%s''',[z,q])
                              r=cur.fetchall()
                              owner()
                  elif ask=='4':
                        owner()
                  elif ask=='5':
                      cur.execute('select vegtables,quantity,price from custmer')
                      f=cur.fetchall()
                      for k,p,c in f:
                          print(k,p,c)
                  elif ask=='6':
                      cur.execute('select veg_name,actual_price,veg_price from inventary')
                      data=cur.fetchall()
                      print("Item  | Profit")
                      print("-"*50)
                      for veg_name, actual_price, veg_price in data:
                          diff = veg_price - actual_price
                      cur.execute('select vegtables,quantity from custmer')
                      j=cur.fetchall()
                      for vegetables,quantity in j:
                          profit=diff*quantity
                          print(f"{veg_name} | {profit}")
                    
                
                  elif ask=='7':
                      running=False
                      break
                  else:
                      break
                      
                         
        else:
            cur.execute('''select * from custmer''')
            data=cur.fetchall()
            print('1.add cart')
            print('2.remove cart')
            print('3.update cart')
            print('4.view')
            print('5.billing')
            print('6.exit')
            while True:
                hey=input('enter an option(1/2/3/4/5/6):')
                if hey =='1':
                    k=input('enter what item wants you:')
                    cur.execute(''' select count(*) from  inventary where veg_name=%s''',[k])
                    r=cur.fetchone()[0]
                    if r>0:
                        quantity=int(input('enter who much you want:'))
                        cur.execute('''insert into custmer(vegtables,quantity) values (%s,%s)''',(k,quantity))
                        g=cur.fetchall()
                        cur.execute ('select veg_price from inventary  where veg_name=%s',[k])
                        s=cur.fetchone()[0]
                        price=quantity*s
                        cur.execute ('update custmer set price=%s where vegtables=%s',[price,k])
                        cur.execute('select veg_name,quantity from inventary where veg_name=%s',[k])
                        data=cur.fetchone()
                        veg_price = data[0]
                        available_qty = data[1]
                        new_qty = available_qty - quantity
                        if new_qty >= 0:
                            cur.execute('UPDATE inventary SET quantity=%s WHERE veg_name=%s', (new_qty, k))
                        con.commit()   
                    else:
                        print('the item is not exists')
                elif hey=='2':
                    k=input('enter what item wants to remove:')
                    cur.execute('select count(*) from custmer where vegtables=%s',[k] )
                    r=cur.fetchone()[0]
                    if r>0:
                        cur.execute('delete from custmer where vegtables=%s',[k])
                        g=cur.fetchall()
                        con.commit()
                        cur.execute('select * from custmer')
                        data=cur.fetchall()
                        for row in data:
                            print(row)
                    else:
                        print('the item is not in the cart')
                elif hey=='3':
                    k=input('enter what item wants to update:')
                    cur.execute('select count(*) from custmer where vegtables=%s',[k] )
                    r=cur.fetchone()[0]
                    if r>0:
                        s=int(input('how much wants to update :'))
                        cur.execute('update custmer set quantity=%s',[s])
                        data=cur.fetchall()
                        cur.execute('select * from custmer')
                        g=cur.fetchall()
                        print(g)
                elif hey=='4':
                    cur.execute('select * from custmer')
                    data=cur.fetchall()
                    print(data)
                elif hey=='5':
                    print('v cube shoopkeper market')
                    name=input('enter name of custmer:')
                    modile_no=int(input('enter mobile_no of custmer:'))
                    print('custmer name :',name)
                    print('custmer mobile no :',modile_no)
                    cur.execute('select vegtables ,price from custmer' )
                    z=cur.fetchall()
                    print(z)
                    cur.execute('select price from custmer')
                    total=cur.fetchall()
                    profittotal=0
                    for i in total: 
                        for j in i:
                            profittotal=profittotal+j
                    print('total billing is :',profittotal)
                    owner()
                else:
                    print('exit')
                    print('thank you vist again')
                    break
            hey=input('you want to closing the shop(yes/no):')
            if hey=='no':
                continue

            else:
                cur.execute('select * from inventary')
                data=cur.fetchall()
                print(data)
            print('okey byee..')
            break
                                      
con.commit()
con.close()
cur.close()

