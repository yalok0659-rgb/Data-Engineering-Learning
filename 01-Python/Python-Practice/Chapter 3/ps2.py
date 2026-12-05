
letter = '''
    Dear <|Name|>,
    You are selected!
    <|Date|>
'''
print(letter.replace("<|Name|>","Alok").replace("<|Date|>","13 November 2026"))