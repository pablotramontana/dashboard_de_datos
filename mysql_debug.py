import sys
import MySQLdb
import pkgutil
print('sys.executable', sys.executable)
print('sys.path[0]', sys.path[0])
print('MySQLdb file:', MySQLdb.__file__)
print('MySQLdb module:', MySQLdb)
print('pkgutil loader mysqlclient:', pkgutil.get_loader('mysqlclient'))
try:
    print('MySQLdb __version__', MySQLdb.__version__)
except Exception as e:
    print('MySQLdb __version__ error', e)

try:
    import _mysql
    print('_mysql', _mysql)
    print('_mysql file', _mysql.__file__)
    print('has __version__', getattr(_mysql, '__version__', 'no'))
except Exception as e:
    print('peer _mysql issue', e)
