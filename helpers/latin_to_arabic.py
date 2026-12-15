c={'b':'ب', 'd':'د', 'f':'ف', 'g':'ڨ', 'h':'ه', 'j':'ج', 'k':'ك', 'l':'ل', 'm':'م', 'n':'ن', 'p':'پ', 'q':'ق', 'r':'ر', 's':'س', 't':'ت', 'v':'ڥ', 'w':'و', 'x':'كس', 'y':'ي', 'z':'ز', 'đ':'ذ', 'ğ':'غ', 'ĝ':'ع', 'ġ':'ء', 'ħ':'ح', 'ꝁ':'خ', 'ş':'ش', 'ŧ':'ث', 'ḍ':'ض', 'ṣ':'ص', 'ṭ':'ط','ď':'ظ'}
v={'a':'َ','e':'ِ','ä':'ً','i':'ٍ','o':'ُ','u':'ٌ','í':'ِيّ','ú':'ُوّ'}
long={'ََ':'َا','ِِ':'ِا','ٍٍ':'ِي','ُُ':'ُا','ٌٌ':'ٌو','ٌُ':'ُو'}
final={'ِ':'ا','ُ':'ُو','ٍ':'ِي', 'َ':'َا'}
conv=c|v

def lattoar(answer):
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
	return x

D = [['tensiit', 'tensiit', 'tensee', 'tenseet', 'tensiine', 'tensiito', 'tenseew'], ['netnsee', 'tetnsee', 'yetnsee', 'tetnsee', 'netnseew', 'tetnseew', 'yetnseew'], ['ꝁannetnsee', 'etnsee', 'ꝁalyetnsee', 'ꝁaltetnsee', 'ꝁannetnseew', 'etnseew', 'ꝁalyetnseew']]

print([[lattoar(i) for i in j] for j in D])