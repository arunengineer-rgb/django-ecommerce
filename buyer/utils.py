def startswith_upper(string):
    sep=string.split('-')
    concentate=''
    for i in sep:
        concentate=concentate+i[0].upper()+i[1:]+' & '
    return concentate[:-3]