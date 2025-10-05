Feature: Calcul dans TestApp (iOS)
  En tant qu'utilisateur
  Je veux calculer une somme simple

  @TNR
  Scenario: Calcul 2 + 3
    Given que TestApp est ouverte
    When je saisis 2 et 3 et je calcule
    Then je vois le résultat 5