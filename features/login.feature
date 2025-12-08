@ui @smoke
Feature: Login en SauceDemo
  Como usuario registrado
  Quiero iniciar sesión en la plataforma
  Para acceder al catálogo de productos

  Background: Estar en la página de inicio
    Given que estoy en la página de login de SauceDemo

  Scenario: Login exitoso con credenciales válidas
    When ingreso el usuario "standard_user" y contraseña "secret_sauce"
    Then debería ver la página de inventario con el título "Products"

  Scenario Outline: Login fallido con varios casos de error
    When ingreso el usuario "<usuario>" y contraseña "<password>"
    Then debería ver un mensaje de error que contiene "<mensaje>"

    Examples: Casos de prueba
      | usuario         | password      | mensaje                                     |
      | locked_out_user | secret_sauce  | Sorry, this user has been locked out        |
      | standard_user   | clave_erronea | Username and password do not match          |
      |                 | secret_sauce  | Username is required                        |