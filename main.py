'''
En esta función se llamará a la carpeta scrapping que se encargará de obtener
los datos de las ofertas de las tiendas.
'''

from scrapping.rokys import rokys
from scrapping.chillis import chillis

if __name__ == '__main__':
    rokys()
    chillis()