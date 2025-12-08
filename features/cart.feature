@ui @regression
Feature: Funcionalidad del Carrito de Compras
  Como usuario comprador
  Quiero agregar items al carrito
  Para poder comprarlos después

  Background: Usuario logueado
    Given que estoy en la página de login de SauceDemo
    And inicio sesión con usuario "standard_user" y contraseña "secret_sauce"

  Scenario: Agregar un producto al carrito
    When agrego el producto "Sauce Labs Backpack" al carrito
    Then el icono del carrito debería mostrar "1"

  Scenario: Agregar múltiples productos
    When agrego el producto "Sauce Labs Backpack" al carrito
    And agrego el producto "Sauce Labs Bike Light" al carrito
    Then el icono del carrito debería mostrar "2"