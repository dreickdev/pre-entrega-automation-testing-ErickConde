import pytest
import subprocess
import os

@pytest.mark.bdd
def test_ejecutar_behave():
    """
    Wrapper para ejecutar la suite de Behave desde Pytest
    Genera reportes en JSON y HTML
    """
    # Crear carpeta de reportes si no existe
    if not os.path.exists("reports"):
        os.makedirs("reports")

    # Comando para ejecutar behave
    # -f html -o reports/behave_report.html : Genera reporte HTML
    # -f json.pretty -o reports/behave_report.json : Genera reporte JSON
    
    comando = [
        "behave",
        "-f", "html",
        "-o", "reports/behave_report.html",
        "-f", "pretty" # Para ver colores en consola también
    ]
    
    # Ejecutamos el comando
    resultado = subprocess.run(comando, capture_output=True, text=True)
    
    # Imprimimos la salida para verla en caso de error
    print(resultado.stdout)
    print(resultado.stderr)
    
    # Validamos que el código de salida sea 0 (Éxito)
    assert resultado.returncode == 0, "Fallaron escenarios de Behave"