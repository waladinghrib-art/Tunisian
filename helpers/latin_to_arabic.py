c={'b':'ب', 'd':'د', 'f':'ف', 'g':'ڨ', 'h':'ه', 'j':'ج', 'k':'ك', 'l':'ل', 'm':'م', 'n':'ن', 'p':'پ', 'q':'ق', 'r':'ر', 's':'س', 't':'ت', 'v':'ڥ', 'w':'و', 'x':'كس', 'y':'ي', 'z':'ز', 'đ':'ذ', 'ğ':'غ', 'ĝ':'ع', 'ġ':'ء', 'ħ':'ح', 'ꝁ':'خ', 'ş':'ش', 'ŧ':'ث', 'ḍ':'ض', 'ṣ':'ص', 'ṭ':'ط','ẓ':'ظ'}
v={'a':'َ','e':'ِ','ä':'ً','i':'ٍ','o':'ُ','u':'ٌ','í':'ِيّ','ú':'ُوّ'}
long={'ََ':'َا','ِِ':'ِا','ٍٍ':'ِي','ُُ':'ُو','ٌٌ':'ٌو','ٌُ':'ُو'}
final={'ِ':'ا','ُ':'ُوا','ٍ':'ِي', 'َ':'َا'}
conv=c|v
arabic_consonants = {letter: latin for latin, letter in c.items() if len(letter) == 1}
arabic_consonants.update({'أ': 'ġ', 'إ': 'ġ', 'ؤ': 'ġ', 'ئ': 'ġ'})

def arabic_consonants_to_latin(text):
	return ''.join(arabic_consonants[letter] if letter in arabic_consonants else letter for letter in text)

def lattoar(answer, alif_maqsura=False):
	if not answer: return ''
	initial = ''.join([conv[j] if j in conv else j for j in answer])
 
	#so words don't start with tashkil
	x = (lambda word: 'ا' + word if word[0] in v.values() else word)(initial)
 
	#replacing consecutive alike letters with one and shadda
	for i in c.values(): x = x.replace(f'{i}{i}',f'{i}ّ')
 
	#replacing consecutive tashkil marks with readables long versions involving vowel letetrs
	for i in long: x = x.replace(i,long[i])
 
	#aesthetically lengthens final vowels, just for readability
	if x[-1] in final: x = x[:-1] + final[x[-1]]
 
	#places tashkil on those aesthetically-added vowel letters
	x = x.replace('اِا','آ').replace('يُو','يو').replace('اُو','او')
 
	if alif_maqsura and x[-1]=='ا': x = x[:-1] + 'ى'
	if x[-1] == 'و': x+='ا'
 
	return x
