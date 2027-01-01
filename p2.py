letter = ''' Dear <|Name|>
           Congratulations! You have been Selected.
            <|Date|>'''

print(letter.replace("<|Name|>", "Shreejita").replace("<|Date|>", "1/01/2027"))
