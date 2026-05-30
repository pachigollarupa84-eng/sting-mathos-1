Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#1.length method
a="scsdvgsfd"
len(a)
9
b="python course"
len(b)
13
c=" "
len(c)
1
d=""
len(d)
0
#2.count method
a="ten ten lite start"
count(a)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count("ten")
2
a.count("k")
0
a.count("q")
0
a.count(" ")
3
a.count("")
19
#3.find a string
b="python"
b.find("h")
3
b.find("n")
5
b.find("a")
-1
b="hello"
b.find("l")
2
c="dddddddd"
c.find("d")
0
#4.escape sequences
#\n-> new line
#\t-> tab space from 4 to 8
a="name\nmailid\tmobilenumber"
print(a)
name
mailid	mobilenumber
n="name:Rupa\nmailid:pachigollarupa84@gmil.com\nmobile:9177888064"
print(n)
name:Rupa
mailid:pachigollarupa84@gmil.com
mobile:9177888064
m="name:Rupa\tphone:9177888064\taddress:pinapaka"
print(m)
name:Rupa	phone:9177888064	address:pinapaka
#5.Replace method
#changing word or replacing another word
s="wait untill you succeed"
s.replace("wait","work")
'work untill you succeed'
b="wait wait until you suceed"
b.replace("wait","work")
'work work until you suceed'
b.replace("wait","work",1)
'work wait until you suceed'
b.replace("wait","work",2)
'work work until you suceed'
c="ten ten ten ten ten twell"
c.replace("ten","hi",4)
'hi hi hi hi ten twell'
c.replace("ten","one",2)
'one one ten ten ten twell'
#6.Upper()
a="code"
a.upper()
'CODE'
d="PYTHON"
d.lower()
'python'
#7.lower()
s="LATHA"
s.lower()
'latha'
c="rupa"
c.upper("r")
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    c.upper("r")
TypeError: str.upper() takes no arguments (1 given)
#to take first letter as capital
#use capitalize()
c.capitalize()
'Rupa'
#to take each word first letter as capital
#use title()
s="i am a student"
s.title()
'I Am A Student'
#isupper()
#islower()
#isdigit()
#isalpha()
a="hello"
a.isupper()
False
a.islower()
True
a.isdigit()
False
a.isalpha()
True
b="hello python"
b.isalpha
<built-in method isalpha of str object at 0x000001FFFF3411F0>
b.isalpha
<built-in method isalpha of str object at 0x000001FFFF3411F0>
b.isalpha()
False
d=23434524
d.isdigit()
Traceback (most recent call last):
  File "<pyshell#78>", line 1, in <module>
    d.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
d="234524"
d.isdigit()
True
#14.alnum()
a="rupa123"
a.alnum()
Traceback (most recent call last):
  File "<pyshell#83>", line 1, in <module>
    a.alnum()
AttributeError: 'str' object has no attribute 'alnum'. Did you mean: 'isalnum'?
a.isalnum()
True
b="rupa@1234"
b.isalnum()
False
#15.startwith() and endswith()
c="java"
c.startwith("j")
Traceback (most recent call last):
  File "<pyshell#89>", line 1, in <module>
    c.startwith("j")
AttributeError: 'str' object has no attribute 'startwith'. Did you mean: 'startswith'?
c.startswith("j")
True
c.startswith("l")
False
c.endswith("a")
True
c.endswith("w")
False
#16.strip()
#lstrip(), rstrip()
a="         rupa      "
a.strip()
'rupa'
a.lstrip()
'rupa      '
>>> a.rstrip()
'         rupa'
>>> n="      hi hello to evry on    "
>>> n.strip()
'hi hello to evry on'
>>> 'hi hello to evry on'
'hi hello to evry on'
>>> #17.split()
>>> a="python java c c++ django mongodb mysql database"
>>> a.split()
['python', 'java', 'c', 'c++', 'django', 'mongodb', 'mysql', 'database']
>>> b="pythonfullstackcourse"
>>> b.split()
['pythonfullstackcourse']
>>> d="i am learning python course"
>>> d.split()
['i', 'am', 'learning', 'python', 'course']
>>> f="hi    hello"
>>> f.split()
['hi', 'hello']
>>> s=["hi hello my world"]
>>> s.split()
Traceback (most recent call last):
  File "<pyshell#113>", line 1, in <module>
    s.split()
AttributeError: 'list' object has no attribute 'split'
>>> s.split()
Traceback (most recent call last):
  File "<pyshell#114>", line 1, in <module>
    s.split()
AttributeError: 'list' object has no attribute 'split'
