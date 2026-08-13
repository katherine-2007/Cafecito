$files = @(
    "c:\Users\user\Downloads\Pagina cafecito\Index\Inicio.html",
    "c:\Users\user\Downloads\Pagina cafecito\Index\fincas.html",
    "c:\Users\user\Downloads\Pagina cafecito\Index\productos.html",
    "c:\Users\user\Downloads\Pagina cafecito\Index\blog.html",
    "c:\Users\user\Downloads\Pagina cafecito\style.css"
)
foreach ($f in $files) {
    if (Test-Path $f) {
        $content = [IO.File]::ReadAllText($f, [System.Text.Encoding]::UTF8)
        
        $content = $content.Replace('pasin', 'pasión')
        $content = $content.Replace('caf', 'café')
        $content = $content.Replace('hectreas', 'hectáreas')
        $content = $content.Replace('Catua', 'Catuaí')
        $content = $content.Replace('innovacin', 'innovación')
        $content = $content.Replace('tradicin', 'tradición')
        $content = $content.Replace('armona', 'armonía')
        $content = $content.Replace('frtiles', 'fértiles')
        $content = $content.Replace('La Vorgine', 'La Vorágine')
        $content = $content.Replace('produccin', 'producción')
        $content = $content.Replace('Navegacin', 'Navegación')
        $content = $content.Replace('reproduccin', 'reproducción')
        $content = $content.Replace('REA', 'ÁREA')
        $content = $content.Replace('PGINA', 'PÁGINA')
        $content = $content.Replace('botn', 'botón')
        $content = $content.Replace('Escrbenos', 'Escríbenos')
        $content = $content.Replace('Mvil', 'Móvil')
        
        $content = $content.Replace('Ã³', 'ó')
        $content = $content.Replace('Ã©', 'é')
        $content = $content.Replace('Ã¡', 'á')
        $content = $content.Replace('Ã­', 'í')
        $content = $content.Replace('Ãº', 'ú')
        $content = $content.Replace('Ã±', 'ñ')
        $content = $content.Replace('Ã“', 'Ó')
        $content = $content.Replace('Ã‰', 'É')
        $content = $content.Replace('Ã ', 'Á')
        $content = $content.Replace('Ãš', 'Ú')
        $content = $content.Replace('Ã‘', 'Ñ')
        $content = $content.Replace('Â¿', '¿')
        $content = $content.Replace('Â¡', '¡')

        [IO.File]::WriteAllText($f, $content, [System.Text.Encoding]::UTF8)
    }
}