Feature: Calcul dans TestApp (iOS)
  En tant qu'utilisateur
  Je veux calculer une somme simple

  Scenario Outline: Calcul de deux nombres
    Given que TestApp est ouverte
    When je saisis <inta> et <intb> et je calcule
    Then je vois le résultat <result>

    Examples:
      | inta | intb | result |
      | 2 | 3 | 5      |
      | 10 | 15 | 250   |
      | 7 | 8 | 15     |