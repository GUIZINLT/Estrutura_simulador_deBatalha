# Simulador de batalha

import random

class Hero:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
    
    def attack(self):
        return random.randint(1, self.attack_power)
    
    def take_damage(self, damage):
        self.health -= damage
        return self.health > 0
    
    def __str__(self):
        return f"{self.name} (HP: {self.health})"

class Archer(Hero):
    def __init__(self, name):
        super().__init__(name, 80, 12)
    
    def attack(self):
        base_damage = super().attack()
        
        return base_damage * 2 if random.random() < 0.3 else base_damage

class Tank(Hero):
    def __init__(self, name):
        super().__init__(name, 150, 8)
    
    def take_damage(self, damage):
        
        reduced_damage = max(1, damage - 3)
        return super().take_damage(reduced_damage)

class Mage(Hero):
    def __init__(self, name):
        super().__init__(name, 70, 15)
    
    def attack(self):
        base_damage = super().attack()
        
        return base_damage + random.randint(1, 8)

class Assassin(Hero):
    def __init__(self, name):
        super().__init__(name, 65, 18)
    
    def attack(self):
        base_damage = super().attack()
        
        return base_damage + (super().attack() if random.random() < 0.4 else 0)

class Warrior(Hero):
    def __init__(self, name):
        super().__init__(name, 100, 10)
    
    def attack(self):
        base_damage = super().attack()
        
        return base_damage * 2 if self.health < 40 else base_damage

class Enemy:
    def __init__(self, health=50, attack_power=6):
        self.health = health
        self.attack_power = attack_power
    
    def attack(self):
        return random.randint(1, self.attack_power)
    
    def take_damage(self, damage):
        self.health -= damage
        return self.health > 0
    
    def __str__(self):
        return f"Inimigo (HP: {self.health})"

class BattleSimulator:
    def __init__(self):
        self.heroes = [
            Archer("Annie"),
            Tank("Harold"), 
            Mage("Yuno"),
            Assassin("Argo"),
            Warrior("Guts")
        ]
        self.enemies = []
    
    def setup_battle(self, num_enemies):
        self.enemies = [Enemy() for _ in range(num_enemies)]
    
    def show_status(self):
        print("\n=== STATUS DA BATALHA ===")
        print("Heróis:", " | ".join(str(hero) for hero in self.heroes if hero.health > 0))
        print("Inimigos:", " | ".join(str(enemy) for enemy in self.enemies if enemy.health > 0))
        print("=" * 30)
    
    def hero_turn(self, hero, enemy):
        damage = hero.attack()
        enemy.take_damage(damage)
        print(f"{hero.name} ataca {enemy} causando {damage} de dano!")
    
    def enemy_turn(self, enemy, hero):
        damage = enemy.attack()
        hero.take_damage(damage)
        print(f"{enemy} ataca {hero.name} causando {damage} de dano!")
    
    def battle(self):
        round_num = 1
        
        while self.heroes and self.enemies:
            print(f"\n--- Rodada {round_num} ---")
            
            
            living_heroes = [h for h in self.heroes if h.health > 0]
            living_enemies = [e for e in self.enemies if e.health > 0]
            
            if not living_heroes or not living_enemies:
                break
            
            hero = random.choice(living_heroes)
            enemy = random.choice(living_enemies)
            
            
            if random.random() < 0.5:
                self.hero_turn(hero, enemy)
                if enemy.health <= 0:
                    print(f"{enemy} foi derrotado!")
                    self.enemies.remove(enemy)
            else:
                self.enemy_turn(enemy, hero)
                if hero.health <= 0:
                    print(f"{hero.name} foi derrotado!")
                    self.heroes.remove(hero)
            
            self.show_status()
            round_num += 1
        
        self.declare_winner()
    
    def declare_winner(self):
        print("\n=== FIM DA BATALHA ===")
        if any(hero.health > 0 for hero in self.heroes):
            print("🎉 Os heróis venceram!")
        else:
            print("💀 Os inimigos venceram!")


def main():
    simulator = BattleSimulator()
    
    try:
        num_enemies = int(input("Quantos inimigos deseja enfrentar? "))
        simulator.setup_battle(num_enemies)
        
        print("\n=== HERÓIS ===")
        for hero in simulator.heroes:
            print(hero)
        
        input("\nPressione Enter para iniciar a batalha...")
        simulator.battle()
    
    except ValueError:
        print("Por favor, digite um número válido.")

if __name__ == "__main__":
    main()