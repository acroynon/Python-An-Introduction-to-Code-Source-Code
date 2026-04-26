import tkinter as tk
import random

class BlackjackGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Blackjack - High Stakes")
        self.root.geometry("500x450")
        
        # Create and Shuffle Deck
        self.deck = self.create_realistic_deck()
        random.shuffle(self.deck)
        
        self.player_hand = []
        self.dealer_hand = []
        
        # UI Elements
        self.status_label = tk.Label(root, text="Press Deal to Start", font=("Arial", 14, "bold"))
        self.status_label.pack(pady=10)
        
        self.dealer_label = tk.Label(root, text="Dealer: ", font=("Arial", 12))
        self.dealer_label.pack(pady=5)
        
        self.player_label = tk.Label(root, text="Player: ", font=("Arial", 12))
        self.player_label.pack(pady=5)
        
        self.btn_frame = tk.Frame(root)
        self.btn_frame.pack(pady=20)
        
        self.hit_btn = tk.Button(self.btn_frame, text="Hit (Deal)", state="disabled", command=self.player_hit)
        self.hit_btn.grid(row=0, column=0, padx=10)
        
        self.stick_btn = tk.Button(self.btn_frame, text="Stick", state="disabled", command=self.dealer_turn)
        self.stick_btn.grid(row=0, column=1, padx=10)
        
        self.start_btn = tk.Button(root, text="New Game", command=self.start_game, bg="#4CAF50", fg="white")
        self.start_btn.pack(pady=10)

    def create_realistic_deck(self):
        suits = ["Spades", "Diamonds", "Clubs", "Hearts"]
        values = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]
        return [{"value": v, "suit": s} for s in suits for v in values]

    def get_hand_value(self, hand):
        value = 0
        aces = 0
        for card in hand:
            if card["value"] in ["Jack", "Queen", "King"]:
                value += 10
            elif card["value"] == "Ace":
                aces += 1
                value += 11
            else:
                value += int(card["value"])
        
        # Adjust for Aces if busting
        while value > 21 and aces:
            value -= 10
            aces -= 1
        return value

    def start_game(self):
        if len(self.deck) < 10: # Reshuffle if deck is low
            self.deck = self.create_realistic_deck()
            random.shuffle(self.deck)
            
        self.player_hand = [self.deck.pop(), self.deck.pop()]
        self.dealer_hand = [self.deck.pop(), self.deck.pop()]
        
        self.hit_btn.config(state="normal")
        self.stick_btn.config(state="normal")
        self.status_label.config(text="Your Turn", fg="black")
        self.update_display(hide_dealer=True)

    def update_display(self, hide_dealer=False):
        p_val = self.get_hand_value(self.player_hand)
        p_text = ", ".join([f"{c['value']} of {c['suit']}" for c in self.player_hand])
        self.player_label.config(text=f"Player ({p_val}):\n{p_text}")
        
        if hide_dealer:
            self.dealer_label.config(text=f"Dealer: {self.dealer_hand[0]['value']} of {self.dealer_hand[0]['suit']}, [Hidden]")
        else:
            d_val = self.get_hand_value(self.dealer_hand)
            d_text = ", ".join([f"{c['value']} of {c['suit']}" for c in self.dealer_hand])
            self.dealer_label.config(text=f"Dealer ({d_val}):\n{d_text}")

    def player_hit(self):
        self.player_hand.append(self.deck.pop())
        if self.get_hand_value(self.player_hand) > 21:
            self.update_display()
            self.end_game("Bust! You Lose.")
        else:
            self.update_display(hide_dealer=True)

    def dealer_turn(self):
        self.hit_btn.config(state="disabled")
        self.stick_btn.config(state="disabled")
        
        player_score = self.get_hand_value(self.player_hand)
        
        # Dealer hits until they beat the player or bust
        while self.get_hand_value(self.dealer_hand) < player_score:
            self.dealer_hand.append(self.deck.pop())
            
        dealer_score = self.get_hand_value(self.dealer_hand)
        self.update_display()
        
        if dealer_score > 21:
            self.end_game("Dealer Busts! You Win!")
        elif dealer_score > player_score:
            self.end_game("Dealer Wins.")
        elif dealer_score == player_score:
            self.end_game("It's a Draw!")

    def end_game(self, message):
        self.status_label.config(text=message)
        self.hit_btn.config(state="disabled")
        self.stick_btn.config(state="disabled")

# Main execution
root = tk.Tk()
game = BlackjackGame(root)
root.mainloop()