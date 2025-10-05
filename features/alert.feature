Feature: Alerte dans TestApp (iOS)
  En tant qu'utilisateur
  Je veux tester l'apparition et la fermeture d'une alerte
  
  @alert
  Scenario: Affichage et fermeture d'une alerte
    Given que TestApp est ouverte
    When je clique sur "show alert"
    Then je vois une alerte avec le titre "Cool title" et le message "this alert is so cool."
    And je ferme l'alerte en cliquant sur "OK"
