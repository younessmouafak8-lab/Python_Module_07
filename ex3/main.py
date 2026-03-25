from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy
from ex3.GameEngine import GameEngine


def main() -> None:
    print("\n=== DataDeck Game Engine ===\n")

    print("Configuring Fantasy Card Game...")
    game_engine = GameEngine()
    factory = FantasyCardFactory()
    strategy = AggressiveStrategy()
    game_engine.configure_engine(factory, strategy)

    print("Simulating aggressive turn...")
    result = game_engine.simulate_turn()
    print(f"Hand: {game_engine.cards_info}\n")
    print("Turn execution:")
    print(f"Strategy: {strategy.get_strategy_name()}")
    print(f"Action: {result}\n")

    print(f"Game report: {game_engine.get_engine_status()}\n")
    print("Abstract Factory + Strategy Pattern: "
          "Maximum flexibility achieved!")


try:
    main()
except Exception as e:
    print(f"{e.__class__.__name__}: {e}")
