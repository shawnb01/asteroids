import sys

import pygame
from logger import log_state, log_event
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


# def restore_documents(originals, backups):
#     filter_func = lambda x: not(x.isdigit())
#     filtered_zip_list = list(zip(list(filter(filter_func, list(originals))), list(filter(filter_func, list(backups)))))
#     uppered = map(lambda x: list(zip(x[0].upper(), x[1].upper())), filtered_zip_list)
#     print(f"Filtered list: {set(uppered)}") # Make this return 
#     # return filtered
    
# # get_median_font_size([4, 3, 2, 1, 5])

def main():
    print(f"Starting Asteroids")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Tick
        dt = clock.tick(60) / 1000

        # Update game objects
        updatable.update(dt)
        
        for a in asteroids:
            if player.collides_with(a):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            
        for s in shots:
            for a in asteroids:
                if s.collides_with(a):
                    log_event("asteroid_shot")
                    s.kill()
                    a.split()
                    break

        # Render
        screen.fill("black")
        for draw in drawable:
            draw.draw(screen)

        
        pygame.display.flip()


if __name__ == "__main__":
    main()
#     pass

# run_cases = [
#     (
#         (
#             ("Mortgage", "Marriage Certificate", "Boot.dev Certificate"),
#             ("VEHICLE TITLE", "MORTGAGE"),
#         ),
#         {"MORTGAGE", "MARRIAGE CERTIFICATE", "BOOT.DEV CERTIFICATE", "VEHICLE TITLE"},
#     ),
#     (
#         (
#             ("ANNUITY", "WATER BILL"),
#             ("Photo Album", "1235023451345", "Year Book"),
#         ),
#         {"ANNUITY", "WATER BILL", "PHOTO ALBUM", "YEAR BOOK"},
#     ),
# ]

# submit_cases = run_cases + [
#     (((), ()), set()),
#     (
#         (
#             ("RECEIPT FOR 1st AND LAST RENT", "School Loan"),
#             ("SCOOTER REGISTRATION", "314159", "ENGLISH MAJOR DEGREE"),
#         ),
#         {
#             "RECEIPT FOR 1ST AND LAST RENT",
#             "SCHOOL LOAN",
#             "SCOOTER REGISTRATION",
#             "ENGLISH MAJOR DEGREE",
#         },
#     ),
# ]


# def test(input1, expected_output):
#     print("---------------------------------")
#     print("Inputs:")
#     print(f" * damaged documents: {input1[0]}")
#     print(f" * back-up documents: {input1[1]}")
#     print(f"Expected: {expected_output}")
#     try:
#         result = restore_documents(*input1)
#     except Exception as e:
#         result = f"Error: {e}"
#     print(f"Actual:   {result}")
#     if result == expected_output:
#         print("Pass")
#         return True
#     print("Fail")
#     return False


# def main():
#     passed = 0
#     failed = 0
#     skipped = len(submit_cases) - len(test_cases)
#     for test_case in test_cases:
#         correct = test(*test_case)
#         if correct:
#             passed += 1
#         else:
#             failed += 1
#     if failed == 0:
#         print("============= PASS ==============")
#     else:
#         print("============= FAIL ==============")
#     if skipped > 0:
#         print(f"{passed} passed, {failed} failed, {skipped} skipped")
#     else:
#         print(f"{passed} passed, {failed} failed")


# test_cases = submit_cases
# if "__RUN__" in globals():
#     test_cases = run_cases

# main()
