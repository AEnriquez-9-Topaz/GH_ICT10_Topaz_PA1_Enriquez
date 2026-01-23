# if-else for Temp Convertion
from pyscript import display, document


def temp_convert(e):
    document.getElementById('output1').innerHTML = ''  # Clear previous output

    Celsius = float(document.getElementById('F').value)

    Final_Celsius = ((Celsius -32) * 5/9)

    if Final_Celsius >= 37.80:
        display(f'Your temperature is {Final_Celsius:.2f} degrees Celsius; you have a fever', target = 'output1')
    else:
        display(f'Your temperature is {Final_Celsius:.2f} degrees Celsius; you do not have a fever', target = 'output1')






    



