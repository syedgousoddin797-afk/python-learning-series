'''
using all types of arguments in a function
pos,keyword,variable,default

1)positional->2)*args->3)default values(function decl), keyword argument(function call)->4)**kwargs
'''
#starter->paneer,gobi,mushroom,babycorn,soup #when u dont know how many values shall be passed args
#chapati->'tawa roti', curry->kaju, rice=friedrice, icecream=vanilla

def place_order(cname,*starters,drink='water',**mains): # all 4 types of argrments are in this function
    print(cname)
    print(starters)
    print(drink)
    print(mains)

place_order('triyon','panner','frenchfries','babycorn','tomatosoup', drink='limesoda',chapati='tawa roti', curry='raju', icecream='vallina')
