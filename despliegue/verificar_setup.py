"""
Script de verificación para el despliegue
Verifica que todas las dependencias y archivos necesarios estén disponibles
"""

import os
import sys

def verificar_dependencias():
    """Verificar que todas las dependencias estén instaladas"""
    print("🔍 Verificando dependencias...")
    dependencias = [
        'streamlit', 'pandas', 'numpy', 'sklearn', 'joblib', 'plotly'
    ]
    
    faltantes = []
    for dep in dependencias:
        try:
            __import__(dep)
            print(f"  ✅ {dep}")
        except ImportError:
            print(f"  ❌ {dep} - NO INSTALADO")
            faltantes.append(dep)
    
    return len(faltantes) == 0, faltantes

def verificar_modelos():
    """Verificar que los archivos del modelo estén disponibles"""
    print("\n🔍 Verificando archivos del modelo...")
    
    rutas_posibles = [
        os.path.join('..', 'modelos', 'mejor_modelo.pkl'),
        os.path.join('modelos', 'mejor_modelo.pkl'),
        os.path.join('..', 'modelos', 'scaler.pkl'),
        os.path.join('modelos', 'scaler.pkl'),
    ]
    
    modelos_ok = False
    scaler_ok = False
    
    # Verificar modelo
    for ruta in [os.path.join('..', 'modelos', 'mejor_modelo.pkl'), os.path.join('modelos', 'mejor_modelo.pkl')]:
        if os.path.exists(ruta):
            print(f"  ✅ mejor_modelo.pkl encontrado en: {ruta}")
            modelos_ok = True
            break
    
    if not modelos_ok:
        print("  ❌ mejor_modelo.pkl NO ENCONTRADO")
    
    # Verificar scaler
    for ruta in [os.path.join('..', 'modelos', 'scaler.pkl'), os.path.join('modelos', 'scaler.pkl')]:
        if os.path.exists(ruta):
            print(f"  ✅ scaler.pkl encontrado en: {ruta}")
            scaler_ok = True
            break
    
    if not scaler_ok:
        print("  ❌ scaler.pkl NO ENCONTRADO")
    
    return modelos_ok and scaler_ok

def verificar_archivos_aplicacion():
    """Verificar que los archivos de la aplicación estén presentes"""
    print("\n🔍 Verificando archivos de la aplicación...")
    
    archivos = ['app.py', 'requirements.txt']
    
    todos_ok = True
    for archivo in archivos:
        if os.path.exists(archivo):
            print(f"  ✅ {archivo}")
        else:
            print(f"  ❌ {archivo} - NO ENCONTRADO")
            todos_ok = False
    
    return todos_ok

def main():
    """Función principal"""
    print("=" * 50)
    print("  Verificación de Setup - Despliegue")
    print("=" * 50)
    
    # Cambiar al directorio del script
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    deps_ok, faltantes = verificar_dependencias()
    modelos_ok = verificar_modelos()
    archivos_ok = verificar_archivos_aplicacion()
    
    print("\n" + "=" * 50)
    print("  RESUMEN")
    print("=" * 50)
    
    if deps_ok:
        print("✅ Dependencias: OK")
    else:
        print(f"❌ Dependencias: FALTANTES - {', '.join(faltantes)}")
        print("   Ejecuta: pip install -r requirements.txt")
    
    if modelos_ok:
        print("✅ Modelos: OK")
    else:
        print("❌ Modelos: NO ENCONTRADOS")
        print("   Asegúrate de ejecutar el notebook para generar los modelos")
    
    if archivos_ok:
        print("✅ Archivos de aplicación: OK")
    else:
        print("❌ Archivos de aplicación: FALTANTES")
    
    if deps_ok and modelos_ok and archivos_ok:
        print("\n🎉 ¡Todo está listo! Puedes ejecutar la aplicación con:")
        print("   streamlit run app.py")
        return 0
    else:
        print("\n⚠️  Hay problemas que deben resolverse antes de ejecutar la aplicación")
        return 1

if __name__ == "__main__":
    sys.exit(main())

