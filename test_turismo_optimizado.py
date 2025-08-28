#!/usr/bin/env python3
"""
Script de prueba optimizado para LTX-Video - Generación de contenido turístico
Optimizado para macOS con MPS y memoria limitada
"""

import os
import sys
from pathlib import Path

# Agregar el directorio actual al path para importar ltx_video
sys.path.insert(0, str(Path(__file__).parent))

from ltx_video.inference import infer, InferenceConfig

def main():
    print("🎬 LTX-Video - Generador de Contenido Turístico (Optimizado)")
    print("=" * 60)
    
    # Configuración optimizada para usar menos memoria
    config = InferenceConfig(
        pipeline_config="configs/ltxv-2b-0.9.8-distilled.yaml",
        prompt="Hermosa playa tropical con aguas azules, palmeras moviéndose, olas rompiendo, cielo despejado, vista panorámica de la costa",
        height=640,  # Resolución más baja para ahorrar memoria
        width=352,   # Resolución más baja para ahorrar memoria
        num_frames=17,  # Múltiplo de 8 + 1 para optimización
        output_path="outputs/video_turismo_optimizado.mp4",
        seed=42
    )
    
    print(f"📝 Prompt: {config.prompt}")
    print(f"🎥 Resolución: {config.width}x{config.height} (optimizada para memoria)")
    print(f"⏱️  Frames: {config.num_frames}")
    print(f"💾 Output: {config.output_path}")
    print(f"🌱 Seed: {config.seed}")
    print(f"⚡ Modelo: 2B distilled (optimizado para velocidad y memoria)")
    print("\n🚀 Iniciando generación...")
    
    try:
        # Generar el video
        infer(config)
        print(f"\n✅ ¡Video generado exitosamente!")
        print(f"📁 Guardado en: {config.output_path}")
        
    except Exception as e:
        print(f"\n❌ Error durante la generación: {e}")
        print("\n💡 Soluciones para problemas de memoria:")
        print("   1. Cierra otras aplicaciones que usen mucha memoria")
        print("   2. Reinicia tu Mac para liberar memoria")
        print("   3. Usa resoluciones más bajas (640x352)")
        print("   4. Reduce el número de frames (17 en lugar de 25)")
        print("   5. Considera usar el modelo FP8 si tienes GPU compatible")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    if success:
        print("\n🎉 ¡Prueba completada! El sistema está funcionando correctamente.")
        print("💡 Ahora puedes generar videos turísticos personalizados.")
    else:
        print("\n🔧 Revisa los errores y optimiza la configuración según tu sistema.")
