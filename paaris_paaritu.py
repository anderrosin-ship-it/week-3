arv = int(input("Sisesta arv: "))

# if-else
if arv % 2 == 0:
    print("Paaris")
else:
    print("Paaritu")

# match-case
match arv % 2:
    case 0:
        print("Paaris")
    case 1:
        print("Paaritu")

# Kolmikoperaator
print("Paaris" if arv % 2 == 0 else "Paaritu")
