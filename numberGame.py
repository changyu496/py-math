from random import randint

def numberGame():
    number = randint(1,100)
    print("我已经从1到100中随机选中一个数组\n")
    guess = int(input("你猜猜是多少\n"))

    while guess:
        if number == guess:
            print("你猜对了，数字就是",number)
            break
        elif number > guess:
            print("不对，你猜的数字太小了\n")
        else:
            print("不对，你猜的数字太大了\n")
        guess = int(input("你继续猜猜是多少\n"))

def greet():
    name = input("你叫什么名字?")
    print("你好, ",name)

numberGame()