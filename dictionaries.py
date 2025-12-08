'''
slownik - słownik, w którym wartoćiami są potencjalne nazwy atrybutów, a kluczami wartość, która jest wykorzystywana
w kodzie. JEst niezbędny, bo niektóre wartości mają swoje aliasy w QGISie, a ich prawdziwa nazwa jest inna
(np. catv_pole_tag). Pozwala na używanie jednej nazwy bez zastanawiania się nad aliasami. Prawdziwe wartości należy
dodawać do słownika wraz z ich powstawaniem.
'''

slownik = {
    'length': ['length', 'LENGTH', 'długość', 'DŁUGOŚĆ' 'dlugosc', 'DLUGOSC'],
    'location': ['location', 'LOCATION', 'lokalizacja', 'LOKALIZACJA', 'Lokalizacja', 'fkh_structure'],
    'spec_id': ['spec_id', 'specyfikacja', 'SPEC_ID', 'SPECYFIKACJA', 'Specyfikacja'],
    'route_length': ['route_length', 'zmierzona długość instalacyjna', 'ROUTE_LENGTH', 'ZMIERZONA DŁUGOŚĆ INSTALACYJNA',
                     'zmierzona dlugosc instalacyjna', 'ZMIERZONA DLUGOSC INSTALACYJNA'],
    'owner_type': ['owner_type', 'typ własności', 'OWNER_TYPE', 'TYP WŁASNOŚCI', 'typ wlasnosci', 'TYP WLASNOSCI',
                   'Typ własności', 'typ_własności', 'upc_ownership_type'],
    'owner': ['owner', 'właściciel', 'OWNER', 'WŁAŚCICIEL', 'wlasciciel', 'WLASCICIEL', 'Właściciel', 'upc_owner'],
    'name': ['name', 'nazwa', 'NAME', 'NAZWA', 'Nazwa', 'catv_pole_tag', 'label'],
    'street_name': ['street_name', 'nazwa ulicy', 'STREET_NAME', 'NAZWA ULICY', 'fk_address'],
    'measured_length': ['measured_length', 'zmierzona długość', 'MEASURED_LENGTH', 'ZMIERZONA DŁUGOŚĆ',
                        'zmierzona dlugosc', 'ZMIERZONA DLUGOSC'],
    'type': ['type', 'typ wykopu', 'TYPE', 'TYP WYKOPU', 'underground_route_type'],
    'fkh_owner': ['fkh_owner']
}


'''
not_NULL_errors - lista błędów, które nie są sprawdzeniem NULLi w atrybutach. Nowe wartości do tej listy należy 
uwzględnić w add_error_columns, by stworzyć kolumnę na błędy tego typu.
'''

not_NULL_errors = ["intersekcjaKabel", "splitterNazwaSpecyfikacja", "typWłasności", "geometriaBudynku", "końcówkiKabla",
                   "lokalizacjaMufy", "duplikatyGeometrii", "duplikatyNazwy", "własnośćLinii"]


'''
groups - lista z grupami warstw w projekcie QGISa. Wykorzystywana do odczytania i zapisania wszystkich warstw do listy.
'''

groups = ["FIBER", "INFRASTRUCTURE", "ADDRESS", "BUILDING", "OPTICAL DEV"]


