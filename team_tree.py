def merry_christmas(team):
    gift = "Merry Christmas!"
    tree = [
        "*Michel*",
        "+Mauricio+*+",
        "*Jorge@Adam*Arshdeep*Prem*",
        "+Roger*Dani+Mitch*",
        "*L1@L2*Automation+Team*",
        "+code*coffee@alarms*deploy*+*",
        "*Merry+Christmas*to@the*whole+team*",
        "+health*happiness@blessings*always*+",
        "|||||",
    ]
    for row in tree:
        print(f"{row:^56}")
    print(f"{gift:^56}")


if __name__ == "__main__":
    merry_christmas(team=None)
