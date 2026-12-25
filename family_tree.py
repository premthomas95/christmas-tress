def merry_christmas(family):
    gift = "Merry Christmas!"
    tree = [
        "*Prem*",
        "+Sheba+*+",
        "*Praveen@Appu*",
        "+Rita*Anu+Prasad*",
        "*Mathews@in*our+hearts*",
        "+family*love@joy*peace*+*",
        "*Merry+Christmas*to@all*of+you*",
        "+health*happiness@blessings*always*+",
        "|||||",
    ]
    for row in tree:
        print(f"{row:^56}")
    print(f"{gift:^56}")


if __name__ == "__main__":
    merry_christmas(family=None)
