str = "talent"
list_enumerate = list(enumerate(str))
print('list(enumerate(str)= )', list_enumerate)
print('len(str)= ', len(str))

# format metd   what is placeholder in py = { } represtefd 
default_order = "{2},{1} and {0}".format('Ram','Sham','Meera', 123)   # make multiplens from it and try somethng new\
print(default_order)     # this is default case

#
default_order = "{n},{m} and {o}".format(m='Ram',n='Sham',o='Meera')   # make multiplens from it and try somethng new\
print(default_order)   # Tuples