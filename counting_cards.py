# https://lmcodequestacademy.com/api/static/problems/counting-cards
def accumalate(person):
    a, b = 0, 0
    for token in person:
        card = token.split("_")[0]
        if card == "ACE":
            a += 1
        elif card == "JACK" or card == "QUEEN" or card == "KING":
            b += 10
        else:
            b += int(card)
    return [a, b]


def count_cards(aces, total):

    for i in range(aces):
        if total + 11 > 21:
            total += 1

        else:
            total += 11
    return total


n = int(input())

for i in range(n):

    player = input().split(" ")
    dealer = input().split(" ")

    player_aces, player_total = accumalate(player)
    dealer_aces, dealer_total = accumalate(dealer)

    p_score = count_cards(player_aces, player_total)
    d_score = count_cards(dealer_aces, dealer_total)

    format = f"Player Score: {p_score} Dealer Score: {d_score} "
    if p_score == 21 and d_score != 21:
        format += "Player Wins!"

    elif d_score == 21 and p_score != 21:
        format += "Dealer Wins!"
    elif p_score == d_score:
        format += "Tie!"

    elif d_score > 21 and p_score < 21:
        format += "Player Wins!"

    elif d_score < 21 and p_score > 21:
        format += "Dealer Wins!"

    print(format)
