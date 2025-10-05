Feature: Gestes sur l’écran Test Gesture (iOS)
  En tant qu’utilisateur
  Je veux pouvoir ouvrir l’écran Test Gesture et effectuer des gestes

  Background:
    Given que TestApp est ouverte

  Scenario: Ouvrir l’écran et vérifier qu’il est chargé
    When j’ouvre l’écran "Test Gesture"
    Then l’écran Test Gesture est affiché
    
  Scenario Outline: Swiper sur la carte
    Given j’ouvre l’écran "Test Gesture"
    When je fais un swipe <direction> sur la carte
    Then l’écran Test Gesture reste visible

    Examples:
      | direction |
      | left      |
      | right     |
