Feature: Swipe horizontal et clic sur JS Foundation (iOS)
  En tant qu'utilisateur
  Je veux faire un swipe horizontal pour afficher la carte JS Foundation et la sélectionner

  Background:
    Given que l'application est ouverte

  @swipe @js
  Scenario: Afficher puis cliquer sur la carte JS Foundation
    When j'ouvre l'onglet "Swipe"
    And je swipe horizontalement jusqu'à voir la carte "JS.FOUNDATION"
    Then je vois la description contenant "The JS Foundation is host to projects"
    When je clique sur la carte "JS.FOUNDATION"
    Then la page OpenJS s'affiche