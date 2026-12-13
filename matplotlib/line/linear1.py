import matplotlib.pyplot as plt
characters = ['Null' , 'SH King' , ' Batman' ,'Ghost']
Scors = [[0,10,15,60,97 ,98] ,
        [0 , 99 , 0 , 99 , 0 , 99] ,
        [0 , 100 , 100 , 100 , 54 , 60] ,
        [100 , 40 , 50 , 70 , 80 ,100]]

plt.plot (Scors[0] , label = 'Null' )
plt.plot (Scors[1] , label = 'Sh_King' )
plt.plot (Scors[2] , label = 'bat' )
plt.plot (Scors[3] , label = 'gh' )


plt.xlabel(' Time')
plt.ylabel('Power Level')
plt.title('Chitooz')

plt.legend(loc = 'lower right')

plt.show()
