import matplotlib.pyplot as plt

#data for three people

chars = ['Null' ,'warden' ,'viden']
Arm = [100 , 70 , 50]
head = [70 , 100 , 10 ]
leg = [50 , 10 , 5]
x1=[0 ,2 , 4 ]
x2 =[0.5 , 2.5 , 4.5]
x3 =[1,3,5]
plt.bar(x1 ,Arm , width = 0.5 , label = 'Arm' , color = 'g')
plt.bar(x2 ,head , width = 0.5 , label = 'head' , color = 'r')
plt.bar(x3 ,leg , width = 0.5 , label = 'Leg' , color = 'b')
plt.xlabel('Chars')
plt.ylabel('Power')
plt.title('three idiom')


plt.show()
