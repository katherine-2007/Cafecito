import os

files = [
    r'c:\Users\user\Downloads\Pagina cafecito\Index\Inicio.html',
    r'c:\Users\user\Downloads\Pagina cafecito\Index\fincas.html',
    r'c:\Users\user\Downloads\Pagina cafecito\Index\productos.html',
    r'c:\Users\user\Downloads\Pagina cafecito\Index\blog.html',
    r'c:\Users\user\Downloads\Pagina cafecito\style.css'
]

replacements = {
    'Ã¡': 'á', 'Ã©': 'é', 'Ã³': 'ó', 'Ã­': 'í', 'Ãº': 'ú', 'Ã±': 'ñ',
    'Ã ': 'Á', 'Ã‰': 'É', 'Ã“': 'Ó', 'Ã ': 'Í', 'Ãš': 'Ú', 'Ã‘': 'Ñ',
    'Â¿': '¿', 'Â¡': '¡',
    'VorÃ¡gine': 'Vorágine',
    'pasiÃ³n': 'pasión',
    'cafÃ©': 'café',
    'hectÃ¡reas': 'hectáreas',
    'innovaciÃ³n': 'innovación',
    'tradiciÃ³n': 'tradición',
    'armonÃ­a': 'armonía',
    'fÃ©rtiles': 'fértiles',
    'CatuaÃ­': 'Catuaí',
    'producciÃ³n': 'producción',
    'NavegaciÃ³n': 'Navegación',
    'reproducciÃ³n': 'reproducción',
    'Ã REA': 'ÁREA',
    'PÃ GINA': 'PÁGINA',
    'botÃ³n': 'botón',
    'EscrÃ­benos': 'Escríbenos',
    'MÃ³vil': 'Móvil',
    'menÃº': 'menú'
}

for filepath in files:
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        content = content.replace('pasin', 'pasión')
        content = content.replace('caf', 'café')
        content = content.replace('hectreas', 'hectáreas')
        content = content.replace('Catua', 'Catuaí')
        content = content.replace('innovacin', 'innovación')
        content = content.replace('tradicin', 'tradición')
        content = content.replace('armona', 'armonía')
        content = content.replace('frtiles', 'fértiles')
        content = content.replace('La Vorgine', 'La Vorágine')
        content = content.replace('produccin', 'producción')
        content = content.replace('Navegacin', 'Navegación')
        content = content.replace('reproduccin', 'reproducción')
        content = content.replace('REA', 'ÁREA')
        content = content.replace('PGINA', 'PÁGINA')
        content = content.replace('botn', 'botón')
        content = content.replace('Escrbenos', 'Escríbenos')
        content = content.replace('Mvil', 'Móvil')
        content = content.replace('men', 'menú')
        content = content.replace('Diseo', 'Diseño')
        content = content.replace('Dinmico', 'Dinámico')
        content = content.replace('Animacin', 'Animación')
        content = content.replace('Tradiccin', 'Tradición')

        for bad, good in replacements.items():
            content = content.replace(bad, good)
            
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)