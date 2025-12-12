import random

# -----------------------------
# 問題集
# -----------------------------
problems = [
    {
        "question": """Pythonの特徴に関する説明で、正しいものはどれか。""",
        "choices": ["Pythonで書いたプログラムは、モジュール群に分割して再利用できない。", "Pythonで書いたプログラムは、C、C++、Javaプログラムより比較的長くなる。", "変数の宣言が不要である。", "Pythonはインタープリタ言語であり、コンパイルが必要である。"],
        "answer": "変数の宣言が不要である。"
    },
    {
        "question": """Pythonのインタープリタに関する説明で、誤っているものはどれか。""",
        "choices": ["インタープリンタを置くディレクトリは、インストール時に指定できる。", "プライマリプロンプト（>>>）が出ているとき、UNIXでは[Ctrl]+[D]キー、Windowsでは[Ctrl]+[Z]キーでインタープリンタが終了する。", "インタープリタは「python -i コマンド [引数]」で起動できる。", "セカンダリプロンプトのデフォルトの記号はドット3つ（...）である。"],
        "answer": "インタープリタは「python -i コマンド [引数]」で起動できる。"
    },
    {
        "question": """インタープリタを起動できるコマンドはどれか。""",
        "choices": ["python -c コマンド [引数]", "python3 -m コマンド [引数]", "py run コマンド [引数]", "python --execute コマンド"],
        "answer": "python -c コマンド [引数]"
    },
    {
        "question": """リストの最後に要素を追加するメソッドはどれか。""",
        "choices": [
            "append()",   # 正解
            "pop()",
            "insert()",
            "extend()"
        ],
        "answer": "append()"
    },
    {
        "question": """辞書のキーをすべて取得するメソッドはどれか。""",
        "choices": [
            "keys()",    # 正解
            "values()",
            "items()",
            "get()"
        ],
        "answer": "keys()"
    },
    {
        "question": """変数a, bの値を入れ替えるPythonの正しいコードはどれか。""",
        "choices": [
            "a, b = b, a",   # 正解
            "swap(a, b)",
            "temp = a; a = b; b = temp",  # 正解と似ているが誤答にする場合は可
            "a = b; b = a"
        ],
        "answer": "a, b = b, a"
    },
    {
        "question": """Pythonで標準出力に文字列を表示する関数はどれか。""",
        "choices": [
            "print()",   # 正解
            "input()",
            "echo()",
            "write()"
        ],
        "answer": "print()"
    },
    {
        "question": """Pythonでコメントを記述する方法はどれか。""",
        "choices": [
            "# コメント",  # 正解
            "// コメント",
            "/* コメント */",
            "-- コメント"
        ],
        "answer": "# コメント"
    },
    {
        "question": """リストの要素を逆順にするメソッドはどれか。""",
        "choices": [
            "reverse()",   # 正解
            "sort()",
            "reversed()",
            "invert()"
        ],
        "answer": "reverse()"
    },
    {
        "question": """数値の計算に関する説明で、誤っているものはどれか。""",
        "choices": ["除算（/）は常にfloat型の結果を返す。切り下げ除算を行なって整数解を得たい場合は//演算子を使う。", "剰余のみを得たい場合は%演算子を使う。", "累乗（**）は掛け算や割り算よりも優先順位が低い。", "対話モードでは、最後に表示した式は変数「_」（アンダースコア）に代入される。"],
        "answer": "累乗（**）は掛け算や割り算よりも優先順位が低い。"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

a = 'Apple'
print(a[5])""",
        "choices": ["e", "エラーになる。", "何も表示されない。", "a"],
        "answer": "エラーになる。"
    },
    {
    "question": """次のコードを実行した結果として、正しいものはどれか。

print(r'C:\sample\\number')""",
    "choices": [
        "エラーになる。",
        "C:\\sample\n    umber",  # 改行して u の位置を揃える
        "C:samplenumber",
        r"C:\sample\number"          # 正解例、raw文字列
    ],
    "answer": r"C:\sample\number"
    },
    {
        "question": """test = "テスト"
print(f"これは{test}\\\\nです")
このコードと同じ出力結果となるコードはどれか。""",
        "choices": ["""print(rf"これは{test}\\nです")""", """print(f"これは{test}です")""", """print(r"これは{test}\\nです")""", """"print(rf"これは{test}/nです")"""],
        "answer": """print(rf"これは{test}\\nです")"""
    },

    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

str = 'pen'
print(str + 'pine' 'apple')""",
        "choices": ["pen", "penpine", "penpineapple", "エラーになる。"],
        "answer": "penpineapple"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

a = [1, 2, 3, 4, 5]
a[-1] = 6
print(a[-1])""",
        "choices": ["6", "5", "[1, 2, 3, 4, 5]", "[1, 2, 3, 4, 6]"],
        "answer": "6"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

a = [1, 2, 3, 4, 5]
a.append(6, 7)
print(a)""",
        "choices": ["1, 2, 3, 4, 5, 6, 7", "1, 2, 3, 4, 5", "6, 7", "エラーになる。"],
        "answer": "エラーになる。"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

x = 10

if x == 10:
    print('a')
    if x <= 10:
        print('b')
        if x > 10:
            print('c')
            if x >= 10:
                print('d')

print('e')""",
        "choices": ["エラーになる。", "e", """a
b
e""", """a
b
d
e"""],
        "answer": """a
b
e"""
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

fruits = ['apple', 'banana']
drinks = ['coffee', 'tea']

for fruit in fruits:
    print(fruit)
    for drink in drinks:
        print(drink)""",
        "choices": ["""apple
coffee
tea
banana
coffee
tea""", """apple
banana
coffee
tea""", """apple
banana
coffee
tea
apple
banana
coffee
tea""", """apple
banana
coffee
tea"""],
        "answer": """apple
coffee
tea
banana
coffee
tea"""
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

for count in range(3, 7, 2):
    print(count)""",
        "choices": ["""0
1
2
3
4
5
6""", """3
6""", """3
5
7""", """3
5"""],
        "answer": """3
5"""
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

for i in range(3):
    if i == 0:
        continue
    print(i)
    for v in ['a', 'b', 'c']:
        print(v)
        break""",
        "choices": ["""1
a
2
a""", """0
a
1
a
2
a""", """1
a
b
c
2
a
b
c""", """1
a
b
c"""],
        "answer": """1
a
2
a"""
    },
    {
        "question": """Pythonのスコープに関する説明で、誤っているものはどれか。""",
        "choices": ["for文の中で代入した変数は、for文の外から参照できる。", "if文の中で代入した変数は、if文の外から参照できる。", "関数の中で代入した変数は、関数の外から参照できる。", "グローバル変数は、for文、if文、関数の中から参照できる。"],
        "answer": "関数の中で代入した変数は、関数の外から参照できる。"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

number = 7

def job(arg=number):
    print(arg)

number = 10

job()""",
        "choices": ["10", "7", "arg", "number"],
        "answer": "7"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

def job(foo, bar):
    print(bar, foo)

job(foo=30, 20)""",
        "choices": ["エラーになる。", "20, 30", "10, 30", "30, 20"],
        "answer": "エラーになる。"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

def job(arg, /):
    print(arg)

job(arg=5)""",
        "choices": ["5", "arg=5", "5 /", "エラーになる。"],
        "answer": "エラーになる。"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

def job(pos, /, arg, *, kwarg):
    print(pos, arg, kwarg)

job(1, arg=2, kwarg=3)""",
        "choices": ["TypeErrorになる。", "SyntaxErrorになる。", "1 2 3", "1 / 2 * 3"],
        "answer": "1 2 3"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

number = [1, 2, 3]

try:
    number.remove(4)
    print(number)
except Exception as e:
    print(e)""",
        "choices": ["[1, 2, 3]", "1, 2, 3", "list.remove(x): x not in list", "ValueError"],
        "answer": "list.remove(x): x not in list"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

file1 = ['a.txt', 'b.jpeg', 'c.txt', 'd.jpeg']

file2 = [s for s in file1 if ".txt" not in s]

print(file2)""",
        "choices": ["['b.jpeg', 'd.jpeg']", "['a.txt', 'c.txt']", "['s']", "エラーになる。"],
        "answer": "['b.jpeg', 'd.jpeg']"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

test = 'one',
print(test)""",
        "choices": ["('one', )", "['one', ]", "{'one', }", "エラーになる。"],
        "answer": "('one', )"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

a = {'one', 'two'}
b = {'two', 'three'}
print(a | b)""",
        "choices": ["{'three', 'one'}", "{'one'}", "{'three', 'one', 'two'}", "{'two'}"],
        "answer": "{'three', 'one', 'two'}"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

a = {x: x**2 for x in (1, 2, 3)}

print(a)""",
        "choices": ["エラーになる。", "{x: 1, x: 4, x: 9}", "{1, 4, 9}", "{1: 1, 2: 4, 3: 9}"],
        "answer": "{1: 1, 2: 4, 3: 9}"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

list = ['b', 'a', 'c']
sorted(list)
print(list)""",
        "choices": ["['a', 'b', 'c']", "['c', 'a', 'b']", "['b', 'a', 'c']", "['c', 'b', 'a']"],
        "answer": "['b', 'a', 'c']"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

if 1 < 2 > 3:
    print('a')
elif 1 < 2 and 2 > 3:
    print('b')""",
        "choices": ["a", "b", "何も表示されない。", "エラーになる。"],
        "answer": "何も表示されない。"
    },
    {
        "question": """次のコードで★★★に入るものはどれか。

import pandas ★★★ pd

df = pd.DataFrame({
    '名前': ['鈴木', '加藤'],
    '役職': ['部長', '主任']
    })

print(df)""",
        "choices": ["from", "and", "or", "as"],
        "answer": "as"
    },
    {
        "question": """次のコードのファイルがある場合、インタープリタで「import module」とインポートしたタイミングで、すぐに「hello」と表示されないようにするには、★★★に何を記述すればいいか。

module.py
-------------------------------
def func():
    print('hello')

if __name__ == '__★★★__':
    func()
-------------------------------""",
        "choices": ["main", "name", "module", "init"],
        "answer": "main"
    },
    {
        "question": """次のコードの★に入る引数として、誤っている説明はどれか。

with open('file.txt', '★') as f:
    f.write('hello')""",
        "choices": ["rは読み込み専用である。", "wは読み書き両用である。", "aは追記用である。", "引数を省略した場合はrとみなされる。"],
        "answer": "wは読み書き両用である。"
    },
    {
        "question": """次のコードの実行結果として正しいものはどれか。

with open("sample.txt", "w") as f:
    f.write("Hello")""",
        "choices": [
            "sample.txt ファイルに 'Hello' が書き込まれる",  # 正解
            "sample.txt ファイルは作成されない",
            "ファイルが閉じられずに残る",
            "文法エラーになる"
        ],
        "answer": "sample.txt ファイルに 'Hello' が書き込まれる"
    },
    {
        "question": """with 文の主な利点はどれか。""",
        "choices": [
            "ファイルやリソースを自動で閉じられる",  # 正解
            "変数の型を自動で推論してくれる",
            "処理速度が速くなる",
            "関数を定義できる"
        ],
        "answer": "ファイルやリソースを自動で閉じられる"
    },
    {
        "question": """次のコードのうち、with 文を正しく使用しているものはどれか。""",
        "choices": [
            """with open("data.txt", "r") as f:
    content = f.read()""",  # 正解
            """with open("data.txt", "r"):
    content = f.read()""",
            """with open("data.txt", "r") f:
    content = f.read()""",
            """open("data.txt", "r") as f:
    content = f.read()"""
        ],
        "answer": """with open("data.txt", "r") as f:
    content = f.read()"""
    },
    {
        "question": """例外の処理に関する説明で、誤っているものはどれか。""",
        "choices": ["try文に複数のexcept節を設定すると、複数の例外に対するハンドラを設けられる。", "try文に複数のexcept節がある場合、例外の型が一致したexcept節はすべて実行される。", "単一のexcept節の中で、タプルを使って複数の例外を指定することができる。", "ハンドラはtry節の中で起きた例外を処理するのみで、except節の中で起きた例外を処理することはない。"],
        "answer": "try文に複数のexcept節がある場合、例外の型が一致したexcept節はすべて実行される。"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

try:
    10 / 0
except (NameError, ValueError):
    print('Error')
except Exception as e:
    print(e)""",
        "choices": ["NameError, ValueError", "Error", "SyntaxError", "division by zero"],
        "answer": "division by zero"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

try:
    print('try')
except:
    print('except')
else:
    print('else')""",
        "choices": ["try", "except", """try
else""", """try
except
else"""],
        "answer": """try
else"""
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

def func(arg):
    1 / arg

try:
    func(0)
except Exception as e:
    print(type(e))""",
        "choices": ["try文のexcept節は、外部の関数で発生した例外を処理できないため、プログラムが終了する。", "try文のtry節は、外部の関数を実行できないため、構文エラーになる。", "<class 'ZeroDivisionError'>", "何も表示されない。"],
        "answer": "<class 'ZeroDivisionError'>"
    },
    {
        "question": """次のコードを実行した結果として、正しいものはどれか。

arg = 'out'

def func1():

    def func2():
        arg = 'local'

    def func3():
        nonlocal arg
        arg = 'nonlocal'

    def func4():
        global arg
        arg = 'global'

    arg = 'in'

    func2()
    print(arg)

    func3()
    print(arg)

    func4()
    print(arg)

func1()
print(arg)""",
        "choices": ["""local
nonlocal
global
out""", """local
nonlocal
nonlocal
out""", """in
nonlocal
global
global""", """in
nonlocal
nonlocal
global"""],
        "answer": """in
nonlocal
nonlocal
global"""
    },
    {
        "question": """次のコードで｢1」の結果を得たい場合、★★★に入れるべきメソッドはどれか。

class Job:
    def ★★★(self, arg):
        self.arg = arg

x = Job(1)

print(x.arg)""",
        "choices": ["__init__", "__name__", "__str__", "func"],
        "answer": "__init__"
    },
    {
        "question": """mathモジュールのfloor関数とceil関数の実行結果として、誤っているものはどれか。
モジュールは「import.math」で読み込んであるものとする。""",
        "choices": [""">>>math.ceil(4.2)
5""", """>>>math.floor(4.6)
4""", """>>>math.floor(0.8)
0""", """>>>math.floor(-1.2)
-1"""],
        "answer": """>>>math.floor(-1.2)
-1"""
    },
    {
        "question": """次のコードを実行して、「1以上、6未満」の整数をランダムに取得したい場合、★★★に入るものはどれか。

import random

random.★★★(1, 6)""",
        "choices": ["randrange", "randint", "sample", "choice"],
        "answer": "randrange"
    },
    {
        "question": """インターネットにアクセスする際に、Pythonの標準モジュールの記述として正しいものはどれか""",
        "choices": ["import requests", "import open", "from urllib.request import urlopen", "標準モジュールはない。"],
        "answer": "from urllib.request import urlopen"
    },
    {
        "question": """メール関連のPythonの標準モジュールとして、正しくないものはどれか。""",
        "choices": ["mail", "mailbox", "smtplib", "poplib"],
        "answer": "mail"
    },
    {
        "question": """loggingモジュールのメッセージを、深刻度の低い順に並べたものはどれか。""",
        "choices": ["DEBUG、INFO、WARNING、ERROR、CRITICAL", "INFO、DEBUG、WARNING、ERROR、CRITICAL", "DEBUG、INFO、WARNING、CRITICAL、ERROR", "INFO、DEBUG、ERROR、WARNING、CRITICAL"],
        "answer": "DEBUG、INFO、WARNING、ERROR、CRITICAL"
    },
    {
        "question": """外部パッケージのインストール、アップグレード、リムーブを行うpipの使い方として、誤った記述はどれか。""",
        "choices": ["pip install requests", "pip install requests==2.6.0", "pip upgrade requests", "pip uninstall requests"],
        "answer": "pip upgrade requests"
    },
    {
        "question": """外部パッケージのアップグレードを行うpipの正しいコマンドはどれか。""",
        "choices": ["pip install --upgrade-requests", "pip install -U-requests", "pip install --upgrade requests", "pip install upgrade requests"],
        "answer": "pip install --upgrade requests"
    },
    {
        "question": """パッケージのリスト「requirements.txt」を作る際に使うコマンドはどれか。""",
        "choices": ["pip list", "pip freeze", "pip export", "pip show"],
        "answer": "pip freeze"
    },
    {
        "question": """Pythonの特徴に関する次の記述のうち、誤っているものはどれか。""",
        "choices": ["Pythonはインタープリタ言語であり、コンパイル等が必要でないため、プログラム開発における時間を節約してくれる。インタープリタは対話的に使うことも可能である。", "PythonはWindows、MacOS、Linuxなど多くの環境で動作する。", "Pythonでは、文のグルーピングはカッコで囲うことでなくインデントで行われるなど、プログラムを小さく読みやすく書けるという特徴がある。ただ変数や引数の宣言は必要である。", "Pythonはフリーのオープンソースソフトウェアである。","Pythonは機械学習やディープラーニング、データ解析、Webアプリケーションなど多くの分野を得意としている。"],
        "answer": "Pythonでは、文のグルーピングはカッコで囲うことでなくインデントで行われるなど、プログラムを小さく読みやすく書けるという特徴がある。ただ変数や引数の宣言は必要である。"
    },
    {
        "question": """Pythonインタープリタに関する次の記述のうち、誤っているものはどれか。""",
        "choices": ["スクリプトファイルを走らせた後に対話モードに入るには、スクリプトファイル名の前に「-i」を入れるとよい。", "プライマリプロンプトの記号は「>>>」である。", "セカンダリプロンプトの記号はデフォルトでは「<<<」である。", "インタープリタを対話モードで起動すると、はじめにバージョンと著作権からはじまるメッセージが、その後にプライマリプロンプトが表示される。","プログラムの冒頭で「# coding: （エンコーディング方式）」のようにすると、デフォルト以外のエンコーディングを使うことも可能である。"],
        "answer": "セカンダリプロンプトの記号はデフォルトでは「<<<」である。"
    },
    {
        "question": """【A】～【E】の行にある#から始まる文字列のうちPythonではコメントとして解釈されないものはどれか。

# あいさつ文を表示します。  …【A】
x = 'Hello' # Helloを変数に代入します。  …【B】
# Worldを変数に  …【C】
               # 代入します。 …【D】
y = 'World !' 
print ('{}!{}!! #あいさつ文はここまでです。'.format(x, y))   …【E】""",
        "choices": ["【A】", "【B】", "【C】", "【D】","【E】"],
        "answer": "【E】"
    },
    {
        "question": """次のコードの実行結果として正しいものはどれか。

a = 10
b = a ** 2
c = b % 20 + 5
d = 8
e = d / b
f = d // c
print ('{0}, {1}'.format(e, f))""",
        "choices": ["0.8, 0", "0.08, 1", "0.08, 0", "0, 1.6","0, 0.8"],
        "answer": "0.08, 1"
    },
    {
        "question": """次のコードの実行結果として正しいものはどれか。

Zen = 'NowIsBetterThanNever'
print('{}{}{}{}'.format(Zen[5], Zen[10], Zen[-7], Zen[-3:-1]))""",
        "choices": ["""Brave""", """BeNow""", """woNTed""", """sNake""","""sNow"""],
        "answer": """Brave"""
    },
    {
        "question": """次の変数Zenに関して指定した場合、実行時にエラーとなるものはどれか。

Zen = 'SimpleIsBetterThanComplex'""",
        "choices": ["Zen[:]", "Zen[1000:]", "Zen[5:1000]", "Zen[0] = 'J'","Zen[:1000] + 'J'"],
        "answer": "Zen[0] = 'J'"
    },
    {
        "question": """次のコードの実行結果として正しいものはどれか。

a, b = 0, 1
while b < 10:
    print(b, end=',')
    a, b = b, a+b""",
        "choices": ["1,1,2,3,5,8,", "1,2,3,5,8,13,", "0,0,1,2,3,5,", "0,1,2,3,4,5,","0,1,2,2,3,5,"],
        "answer": "1,1,2,3,5,8,"
    },
    {
        "question": """次のような結果を得たい場合、コードの【A】の行に入る適切なものはどれか。なお【A】に入るものは、★aの行と同じ数の空白でインデントされている。

[ 実行結果 ]
2 is a prime number
3 is a prime number
4 equals 2 * 2

[ コード ]
for n in range(2, 10):
    for x in range(2 ,n):     …★a
        if n % x == 0:
            print(n, 'equals', x, '*', n//x)
            break
    【A】
        print(n,'is a prime number')

        continue
    break""",
        "choices": ["then:", "elseif:", "else:", "elif:","continue:"],
        "answer": "else:"
    },
    {
        "question": """次のコードの実行結果として正しいものはどれか。

colors = ['red', 'green', 'blue']
colors.append('yellow')
colors.insert(0,'purple')
for color in colors[2:]:
    print(color, len(color), end = ', ')""",
        "choices": ["red, green, blue, 3,", "red 3, green 3, blue 3,", "red 3, green 5, blue 4,", "green 5, blue 4, yellow 6,","green 5, blue 4, purple 6,"],
        "answer": "green 5, blue 4, yellow 6,"
    },
    {
        "question": """次のコードの実行結果として正しいものはどれか。

for i in range(-10, -30, -5):
    print(i, end=", ")""",
        "choices": ["-10, -5, 0, 5,", "-5, 0, 5, 10,", "-10, -15, -20, -25, -30,", "-15, -20, -25, -30,","-10, -15, -20, -25,"],
        "answer": "-10, -15, -20, -25,"
    },
    {
        "question": """次の結果を得たい場合、コードの2行目以降を代替するものとして正しいものはどれか。なお各選択肢の次の行には「 print(i, v) 」が記述されるものとする。

[ 実行結果 ]
0 Now
1 is
2 better
3 than
4 never

[コード]
Zen = ['Now','is','better','than','never']
for i in range(len(Zen)):
    print(i, Zen[i])""",
        "choices": ["for i ,v in count(Zen):", "for i ,v in enumerate(Zen):", "in i ,v for calculate(Zen):", "in i ,v for number(Zen):","for i ,v in list(Zen):"],
        "answer": "for i ,v in enumerate(Zen):"
    },
    {
        "question": """i = 5
i = 6

def f(arg = i):
    i = 7
    print(arg)

i = 8
i = 9

f()""",
        "choices": ["5", "6", "7", "8","9"],
        "answer": "6"
    },
    {
        "question": """次のコードに関し、【A】の行の出力として正しいものはどれか。

[コード]
def culc(a, b=1, squares=[], cubes=[]):
    squares.append(a ** 2)
    cubes.append(b ** 3)
    return squares, cubes

print(culc(1))
print(culc(2, 3))
print(culc(3, 4)) 【A】
print(culc(4, 5))""",
        "choices": ["([6], [12])", "([2, 4, 6], [2, 9, 12])", "([1, 1], [4, 9], [9, 16])", "([1, 4, 9], [1, 27, 64])","([1, 4, 16], [1, 27, 125])"],
        "answer": "([1, 4, 9], [1, 27, 64])"
    },
    {
        "question": """次の関数を呼び出す際に、引数の指定として正しいものはどれか。

def location(city, state, country='Japan'):
    print("I live in",country,".")
    print("My company is located in",city,",",state,".")""",
        "choices": ["location(state='Tokyo', city='chiyoda')", "location(state='California', country='USA', 'San Francisco')", "location(city='Haryono', state='Jakarta', zipcode='12830')", "location('Geelong', city='Melbourne')","location()"],
        "answer": "location(state='Tokyo', city='chiyoda')"
    },
    {
        "question": """次のコード1行目の【A】に入るものとして正しいものはどれか。

[コード]
def shop(name, 【A】):
    print("flowershop:", name)
    for arg in arguments:
        print(arg)
    print("**Recommended**")
    keys = sorted(keywords.keys())
    for kw in keys:
        print(kw, ":", keywords[kw])

shop("Iris","Open: 9:30 am","Close: 10:30 pm","Monday and holidays are closed.",bouquet="Sunflower",plants="Pachira",dried="Rose")

[実行結果]
flowershop: Iris
Open: 9:30 am
Close: 10:30 pm
Monday and holidays are closed.
**Recommended**
bouquet : Sunflower
dried : Rose
plants : Pachira""",
        "choices": ["arguments, keywords", "*keywords, **arguments", "*arguments, **keywords", "**arguments, *keywords","**keywords, *arguments"],
        "answer": "*arguments, **keywords"
    },
    {
        "question": """次の記述のうち、正しいものはどれか。""",
        "choices": ["docstringの1行目では、オブジェクトの目的を丁寧に記述し、母国語の異なるエンジニアが読んだ場合にも誤解が生じないようあえて冗長に説明するべきである。", "docstringはコンパクトにまとめ、空行は避けるべきである。", "コメント行は独立させず、該当コードについての説明であることが明示されるよう、同じ行に記述すべきである。", "演算子の周囲やカンマの後ろ、カッコの内側にもスペースを入れ読みやすさに配慮すべきである。","国際的な環境で使用する予定のコードでは、PythonのデフォルトであるUTF-8か、さらにプレーンなASCIIが常に最良である。"],
        "answer": "演算子の周囲やカンマの後ろ、カッコの内側にもスペースを入れ読みやすさに配慮すべきである。"
    },
    {
        "question": """次の結果を得たい場合に、コードの1行目～3行目を代替し同じ結果を出力するものとして正しいものはどれか。

[ 実行結果 ]
[0, 1, 8, 27, 64]

[ コード ]
cubes = []
for x in range(5):
    cubes.append(x ** 3)

print(cubes)""",
        "choices": ["cubes = [x ** 3 for range(5) in x]", "cubes = [x ** 3 for x in range(5)]", "cubes = [x in range(5) for x ** 3]", "cubes = [x in x ** 3 for range(5)]","cubes = [x for x ** 3 in range(5)]"],
        "answer": "cubes = [x ** 3 for x in range(5)]"
    },
    {
        "question": """次の実行結果を得たい場合に、コードの【A】に入るものとして正しいものはどれか。

[実行結果]
[5, 25, 125]

[コード]
matrix = 【A】
power = [row[2] for row in matrix]
print(power)""",
        "choices": ["[[2, 3, 5], [4, 9, 25], [8, 27, 125]]", "[[2, 4, 8], [3, 9, 27], [5, 25, 125]]", "[[2, 4, 8], [5, 25, 125], [3, 9, 27]]", "[[5, 3, 2], [25, 9, 4], [125, 27, 8]]","[[0, 5], [1, 25], [2, 125]]"],
        "answer": "[[2, 3, 5], [4, 9, 25], [8, 27, 125]]"
    },
    {
        "question": """次の実行結果を得たい場合に、コードの【A】と【B】に入るものの組み合わせとして正しいものはどれか。

[ 実行結果 ]
deque(['cow', 'dog', 'elephant', 'fox'])

[ コード ]
from 【A】 import deque
queue = deque(["bear", "cow", "dog", "elephant","fox"])
queue.append("goat")
【B】
queue.pop()
print(queue)""",
        "choices": ["【A】collections  【B】queue.popleft()", "【A】collections  【B】queue.pop(1)", "【A】collection  【B】queue.removeleft('bear')", "【A】collection  【B】queue.delete()","【A】collectitems  【B】queue.pop('bear')"],
        "answer": "【A】collections  【B】queue.popleft()"
    },
    {
        "question": """次のコードの実行結果として正しいものはどれか。

list = [-10, 1, 15, 20, 30]
list.insert(2,5)
list.append(50)
list.sort(reverse = True)
list.pop(-1)
print(list)""",
        "choices": ["[-10, 1, 5, 20, 30]", "[30, 20, 5, 1, -10]", "[50, 2, 30, 20, 15, 1]", "[50, 30, 20, 15, 5, 1]","[50, 30, 20, 5, 1]"],
        "answer": "[50, 30, 20, 15, 5, 1]"
    },
    {
        "question": """次のコードの実行結果として正しいものはどれか。

Zen = 'ExplicitIsBetterThanImplicit'
print(Zen[1:20:3])""",
        "choices": ["Elistra", "EpiiIB", "EiItT", "xitBtTn","xcsthm"],
        "answer": "xitBtTn"
    },
    {
        "question": """データ構造に関する次の記述のうち誤っているものはどれか。""",
        "choices": ["タプルは変更不能（immutable）、リストと集合は変更可能（mutable）である。", "ディクショナリは変更不能（immutable）であるがキーの型は変更可能（mutable）であり、その値は一意でなければならない。", "ディクショナリは、全要素が「キー」と「値」のペアであるという点で、リストやタプルと大きく異なる。", "集合には、「順序を持たない」「同一の値の要素を重複して持つことができない」などの特徴がある。","リスト、タプル、集合、ディクショナリには、反復可能（iterable）であるという共通点がある。"],
        "answer": "ディクショナリは変更不能（immutable）であるがキーの型は変更可能（mutable）であり、その値は一意でなければならない。"
    },
    {
        "question": """次のうち対話モードで入力したときに「True」が返されるのはどれか。""",
        "choices": ["(1, 2, 3, 4) > (1, 2, 5)", "'PHP' < 'Perl' < 'Python'", "(1, 2) > (1, 2, -1)", "(10, 20) != (10.0, 20.0)","(1, 2, ('bb', 'a')) > (1, 2, ('bcd', 'b'))"],
        "answer": "'PHP' < 'Perl' < 'Python'"
    },
    {
        "question": """モジュールに関する次の記述のうち、誤っているものはどれか。""",
        "choices": ["モジュールとは、Pythonの定義や文が入ったファイルである。そのファイル名は、モジュール名に接尾辞「.py」を付けたものである。", "あるモジュールがインポートされるときにインタープリタが検索する順序は、まずビルトインモジュール、次にsys.path変数で得られるディレクトリ、最後にシンボリックリンクを置いてあるディレクトリである。", "sys.pathが初期化されている場所は、入力スクリプトのあるディレクトリ、PYTHONPATH、インストールごとのデフォルトである。", "モジュール読み込みの高速化のため、Pythonはコンパイル済みのモジュールを「__pycache__」ディレクトリに、例えば「module.バージョン名.pyc」のような名前でキャッシュする。","Pythonには標準モジュールのライブラリが付属する。"],
        "answer": "あるモジュールがインポートされるときにインタープリタが検索する順序は、まずビルトインモジュール、次にsys.path変数で得られるディレクトリ、最後にシンボリックリンクを置いてあるディレクトリである。"
    },
    {
        "question": """モジュールが定義している名前を対話モードで確認したい。次のスクリプトの2行目【A】に入るものとして正しいものはどれか。

import sys
【A】""",
        "choices": ["mod(systems)", "mod(sys)", "mod()", "dir(mod)","dir(sys)"],
        "answer": "dir(sys)"
    },
    {
        "question": """次のコードの実行結果として正しいものはどれか。

import math
print('{1:.3f}, {0:.5f}'.format(math.pi, math.e))""",
        "choices": ["1:3.141f, 0:2.71828f", "0:2.71828f, 1:3.141f", "3.141, 2.71828", "2.718, 3.14159","2.71828 3.141"],
        "answer": "2.718, 3.14159"
    },
    {
        "question": """28. 
次のコードを実行して「整数a:」に「5」、「整数b:」に「0」を入力した場合の正しい結果はどれか。なお選択肢中の「, 」は改行に読み替えること。

try:
    int_a = int(input('整数a:'))
    int_b = int(input('整数b:'))
    print(int_a ** 2)
    print((int_a ** 2) / int_b)
except(ValueError) as v:
    print(type(v))
    print('C')
except(ZeroDivisionError) :
    print('D')
except:
    print('E')
else:
    print('F')
finally:
    print('G')""",
        "choices": ["25, C, F, G", "25, 0, C, G", "25, D, G", "25, D, F, G","25, 0, D, F, G"],
        "answer": "25, D, G"
    },
    {
        "question": """エラーと例外に関する次の記述のうち誤っているものはどれか。""",
        "choices": ["Pythonのエラーには2つの種類がある。構文エラーと例外である。構文エラーはパース上のエラーとも呼ばれる。", "文や式が構文的に正しくても、実行しようとするときにエラーが生じることがある。実行中に検知されるエラーは例外と呼ばれ、これは必ずしも致命的なものではない。", "例外のほとんどはプログラムでは処理されず、その結果はエラーメッセージに現れる。エラーメッセージの最終行には、NameError、TypeErrorなど例外の型が記されている。", "[Ctrl]+[C]キーなどでユーザーがプログラムに割り込みをかけると、KeyboardInterrupt例外が送出される。","パーサ（構文解釈器）は違反のある行を表示し、最後にエラーが検知された点を小さな矢印で示す。エラーは矢印より後のトークンが原因である。"],
        "answer": "パーサ（構文解釈器）は違反のある行を表示し、最後にエラーが検知された点を小さな矢印で示す。エラーは矢印より後のトークンが原因である。"
    },
    {
        "question": """次のスクリプトを実行した場合には適切な方法であるクリーンアップがなされる。具体的にはどのような処理がなされているか。

with open("file.txt") as f:
    for line in f:
        print(line, end="")""",
        "choices": ["f.clean()", "f.close()", "file.clean()", "close('file.txt')","file.close()"],
        "answer": "f.close()"
    },
    {
        "question": """次の実行結果を得たい場合、コードの【A】【B】に入る組み合わせとして適切なものはどれか。

[ 実行結果 ]
Saya is a
intelligent
speedster.

[コード]
class OurException(Exception):
    pass
def raise_her_exception(a):
    print(a, 'is a')
    raise 【A】
    print('easygoing person.')
def func(key: int):
    try:
        if key == 0:
            raise_her_exception('Saya')
    except OurException as e:
        print('intelligent')
        raise 【B】

key = 0
try:
    func(key)
except Exception as f:
    print('speedster.')""",
        "choices": ["【A】OurException  【B】Exception", "【A】Exception  【B】OurException", "【A】Exception  【B】raise_her_exception", "【A】何も入らない  【B】Exception","【A】何も入らない  【B】何も入らない"],
        "answer": "【A】OurException  【B】Exception"
    },
    {
        "question": """クラスに関する次の記述のうち、誤っているものはどれか。""",
        "choices": ["名前空間とは、名前とオブジェクトの対応付け（マッピング）のことである。名前空間で重要なのは、異なる名前空間同志の名前には一切の関わりがないということである。", "関数のローカル名前空間は関数がコールされたときに作られ、関数から戻ったり関数内で処理されない例外を送出したりしたとき削除される。", "スコープとは、ある名前空間から直接アクセスできる、プログラムテキスト上の範囲のことである。", "クラスに__init__()メソッドが定義してあると、新規生成されたインスタンスに対して自動的に__init__()メソッドがコールされる。ただし__init__()メソッドに引数を与えることはできない。","クラスオブジェクトは２種類の操作をサポートする。属性参照とインスタンス化である。クラスのインスタンス化には関数の表記法が使われる。"],
        "answer": "クラスに__init__()メソッドが定義してあると、新規生成されたインスタンスに対して自動的に__init__()メソッドがコールされる。ただし__init__()メソッドに引数を与えることはできない。"
    },
    {
        "question": """次の実行結果を得たい場合、コードの【A】【B】の行に入る組み合わせとして適切なものはどれか。なお【A】は★aの行と、【B】は★bの行と同じ数の空白でインデントされている。

[ 実行結果 ]
I'm Saya.
I'm Magatama.
I'm David.

[ コード ]
class kusanagi():
    def s(self):
        print("I'm Saya.")   …★a  
        【A】
    def m(self):    …★b
        print("I'm Magatama.")

class onimaru(kusanagi):
    【B】
        print("I'm David.")

k = kusanagi()
o = onimaru()
k.s()
o.d()""",
        "choices": ["【A】self(m):  【B】self(d)", "【A】self(m):  【B】def d(self):", "【A】self(m)  【B】self.d()", "【A】self.m()  【B】def d(self):","【A】self.m()  【B】self.d()"],
        "answer": "【A】self.m()  【B】def d(self):"
    },
    {
        "question": """コマンドライン上で「python3 script.py one two three four five」を実行したときに、以下の結果を得たい。コード2行目の【A】に入るものとして正しいものはどれか。

[ 実行結果 ]
['one', 'two', 'three']

[ コード ]
import sys
print(【A】)""",
        "choices": ["sys.args[1:4]", "sys.args[1:3]", "sys.argv[1:4]", "sys.argv[1:3]","sys.argv[0:2]"],
        "answer": "sys.argv[1:4]"
    },
    {
        "question": """次の正規表現を用いたコードの【A】の部分に入れたときエラーとなるものはどれか。

import re
prog = re.compile('(K|S)us(a|u)n(a|o)(o|m)?g?i?(saya)?', re.IGNORECASE)
【A】
print(ret[0])""",
        "choices": ["ret = prog.search('KUSANAGI')", "ret = prog.search('kusunomi')", "ret = prog.search('SUSANOO')", "ret = prog.search('kusanomi')","ret = prog.search('Kusaneiro')"],
        "answer": "ret = prog.search('Kusaneiro')"
    },
    {
        "question": """statisticsモジュールを使って、データの平均、中央値、分散を求めたい。次のコードの【A】【B】【C】に入りうる組み合わせとして正しいものはどれか。

import statistics
data = [1,10,15,20,25,30,35]
rslt1 = statistics.【A】(data)
rslt2 = statistics.【B】(data)
rslt3 = statistics.【C】(data)
print(rslt1, rslt2, rslt3)""",
        "choices": ["mean median variance", "mean center scatter", "average middle variance", "balance median scatter","average median variance"],
        "answer": "mean median variance"
    },
    {
        "question": """今日の日付を得たい場合、次のコード1行目の【A】に入る適切なものはどれか。

【A】
now = date.today()
print(now)""",
        "choices": ["import date", "from datetime import date", "import date from datetime", "from date","import datetime from date"],
        "answer": "from datetime import date"
    },
    {
        "question": """loggingモジュールのメッセージの優先度として正しいものはどれか。左から順に優先度が高いものとする。""",
        "choices": ["ERROR、CRITICAL、WARNING、INFO、DEBUG", "ERROR、CRITICAL、WARNING、DEBUG、INFO", "CRITICAL、ERROR、WARNING、DEBUG、INFO", "CRITICAL、ERROR、WARNING、INFO、DEBUG","CRITICAL、WARNING、ERROR、INFO、DEBUG"],
        "answer": "CRITICAL、ERROR、WARNING、INFO、DEBUG"
    },
    {
        "question": """仮想環境とパッケージに関する次の記述のうち誤っているものはどれか。""",
        "choices": ["Pythonの仮想環境とは、特定バージョンのPythonのインストール実体を含む、独立に機能するディレクトリツリーおよびパッケージなどから成り立つものである。", "仮想環境をアクティベートしたら、pipを使ってパッケージのインストール、アップグレード、リムーブができる。pipはデフォルトではPython Package Indexからパッケージをインストールする。", "pip install --upgrade とすることで当該パッケージを最新バージョンにアップグレードすることができる。", "pip uninstall にパッケージ名を指定すると、その仮想環境からパッケージを削除できる。削除対象となるパッケージの複数指定はできない。","pip listはその仮想環境にインストールされたすべてのパッケージを表示する。pip freezeも同様の働きをするが、出力形式が異なる。"],
        "answer": "pip uninstall にパッケージ名を指定すると、その仮想環境からパッケージを削除できる。削除対象となるパッケージの複数指定はできない。"
    },
    {
        "question": """次の記述に関して誤っているものはどれか。""",
        "choices": ["変数とモジュールの補完はインタープリタの起動時に自動で有効になっている。", "[Tab]キーを押すと補完機能が呼び出せる。この機能はPythonの文（命令）の名前、現在のローカル変数、使用できるモジュール名を検索するものである。", "デフォルト設定ではユーザーディレクトリの「.pyhistory」ファイルにヒストリが保存される。ヒストリは対話型インタープリタセッションで利用できる。", "拡張された対話型インタープリタとしてbpythonがある。これはタブ補完、オブジェクト探索、高度なヒストリ管理などの機能を持つ。","bpythonに類似した拡張対話環境にIPythonがある。IPythonは「pip install ipython」でインストールでき、IPythonの対話モードはipythonコマンドで起動できる。"],
        "answer": "デフォルト設定ではユーザーディレクトリの「.pyhistory」ファイルにヒストリが保存される。ヒストリは対話型インタープリタセッションで利用できる。"
    }
]

# -----------------------------
# 問題をランダムに並べ替える
# -----------------------------
random.shuffle(problems)

# -----------------------------
# 結果保存用リスト
# -----------------------------
results = []

# -----------------------------
# 出題ループ
# -----------------------------
for idx, problem in enumerate(problems, start=1):
    print(f"\n問題 {idx}:")
    print(problem["question"])

    # 選択肢をランダム化
    shuffled_choices = random.sample(problem["choices"], len(problem["choices"]))
    answer_index = shuffled_choices.index(problem["answer"]) + 1  # 1からの番号

    # 選択肢表示
    for i, choice in enumerate(shuffled_choices, start=1):
        print(f"{i} : {choice}")

    # 入力処理
    user_input = input("\n番号で答えてください: ")

    # 入力チェック
    try:
        if not user_input.isdigit():
            raise ValueError(f"入力エラー: {user_input} は正しい番号ではありません。")
        user_answer = int(user_input)
        if not 1 <= user_answer <= len(shuffled_choices):
            raise ValueError(f"入力エラー: {user_answer} は選択肢の番号ではありません。")
    except ValueError as e:
        print(e)
        user_answer = None  # エラーの場合は None

    # 正解判定
    is_correct = (user_answer == answer_index)

    # 結果を保存
    results.append({
        "question": problem["question"],
        "choices": shuffled_choices,
        "correct_answer": answer_index,
        "user_answer": user_answer,
        "is_correct": is_correct
    })

# -----------------------------
# 結果集計
# -----------------------------
total_correct = sum(1 for r in results if r["is_correct"])
print(f"\n正解数: {total_correct}/{len(problems)}")

# -----------------------------
# 結果詳細（確認用）
# -----------------------------
for idx, r in enumerate(results, start=1):
    print(f"\n問題 {idx}: {r['question']}")
    print(f"あなたの回答: {r['user_answer']}")
    print(f"正解番号: {r['correct_answer']}")
    print(f"正解か: {r['is_correct']}")
    
end =input("\nEnterキーを押して終了します。")
