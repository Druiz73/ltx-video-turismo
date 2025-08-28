#!/usr/bin/env python3
"""
Script de prueba para LTX-Video - Generación de contenido turístico
"""

import os
import sys
from pathlib import Path

# Agregar el directorio actual al path para importar ltx_video
sys.path.insert(0, str(Path(__file__).parent))

from ltx_video.inference import infer, InferenceConfig

def main():
    print("🎬 LTX-Video - Generador de Contenido Turístico")
    print("=" * 50)
    
    # Configuración para generar un video turístico
    config = InferenceConfig(
        pipeline_config="configs/ltxv-2b-0.9.8-distilled.yaml",
        prompt="Una hermosa playa tropical con aguas cristalinas azules, palmeras moviéndose suavemente con la brisa, olas rompiendo en la orilla, cielo despejado con nubes blancas, vista panorámica de la costa, perfecta para vacaciones",
        height=704,
        width=1216,
        num_frames=25,  # Aproximadamente 1 segundo a 30 FPS
        output_path="outputs/video_turismo_tropical.mp4",
        seed=42
    )
    
    print(f"📝 Prompt: {config.prompt}")
    print(f"🎥 Resolución: {config.width}x{config.height}")
    print(f"⏱️  Frames: {config.num_frames}")
    print(f"💾 Output: {config.output_path}")
    print(f"🌱 Seed: {config.seed}")
    print("\n🚀 Iniciando generación...")
    
    try:
        # Generar el video
        infer(config)
        print(f"\n✅ ¡Video generado exitosamente!")
        print(f"📁 Guardado en: {config.output_path}")
        
    except Exception as e:
        print(f"\n❌ Error durante la generación: {e}")
        print("💡 Asegúrate de tener los modelos descargados")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    if success:
        print("\n🎉 ¡Prueba completada! Puedes usar este script como base para tu proyecto turístico.")
    else:
        print("\n🔧 Revisa los errores y asegúrate de tener todo configurado correctamente.")
