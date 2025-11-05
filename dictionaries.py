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
    'route_lenght': ['route lenght', 'zmierzona długość instalacyjna', 'ROUTE LENGHT', 'ZMIERZONA DŁUGOŚĆ INSTALACYJNA',
                     'zmierzona dlugosc instalacyjna', 'ZMIERZONA DLUGOSC INSTALACYJNA'],
    'owner_type': ['owner_type', 'typ własności', 'OWNER_TYPE', 'TYP WŁASNOŚCI', 'typ wlasnosci', 'TYP WLASNOSCI',
                   'Typ własności', 'typ_własności', 'upc_ownership_type'],
    'owner': ['owner', 'właściciel', 'OWNER', 'WŁAŚCICIEL', 'wlasciciel', 'WLASCICIEL', 'Właściciel', 'upc_owner'],
    'name': ['name', 'nazwa', 'NAME', 'NAZWA', 'Nazwa', 'catv_pole_tag'],
    'street_type': ['street_type', 'typ ulicy', 'STREET_TYPE', 'TYP ULICY'],
    'street_name': ['street_name', 'nazwa ulicy', 'STREET_NAME', 'NAZWA ULICY', 'fk_address'],
    'number': ['number', 'numer', 'NUMBER', 'NUMER', 'street_number', 'parcel_numbers'],
    'measured_length': ['measured_length', 'zmierzona długość', 'MEASURED_LENGTH', 'ZMIERZONA DŁUGOŚĆ',
                        'zmierzona dlugosc', 'ZMIERZONA DLUGOSC'],
    'type': ['type', 'typ wykopu', 'TYPE', 'TYP WYKOPU']
}


'''
not_NULL_errors - lista błędów, które nie są sprawdzeniem NULLi w atrybutach. Nowe wartości do tej listy należy 
uwzględnić w add_error_columns, by stworzyć kolumnę na błędy tego typu.
'''

not_NULL_errors = ["intersekcjaKabel", "splitterNazwaSpecyfikacja", "typWłasności", "geometriaBudynku", "końcówkiKabla",
                   "lokalizacjaMufy", "duplikatyGeometrii", "duplikatyNazwy"]


'''
groups - lista z grupami warstw w projekcie QGISa. Wykorzystywana do odczytania i zapisania wszystkich warstw do listy.
'''

groups = ["FIBER", "INFRASTRUCTURE", "ADDRESS", "BUILDING"]


'''
self.first_start  
self.errors = []  # lista na błędy do wpisania do pliku .txt.
self.ERRORS_DICT = {}  # słownik na nazwy błędów i błędy do wpisywania do kolumn błędów
self.required_NULL_checks = {}  # słownik, gdzie klucze to warstwy, a wartości to atrybuty, gdzie sprawdzamy nulle
self.required_typ_wlasnosci_checks = {}  # słownik z warstwami, gdzie sprawdzamy typ własności
self.required_geometry_checks = {}  # słownik z warstwami, gdzie sprawdzamy zduplikowaną geometrię
self.required_nazwa_checks = {}  # słownik z warstwami, gdzie sprawdzamy zduplikowane nazwy
self.layer_names = []  # lista nazw warstw w projekcie
self.progressMessageBar = iface.messageBar().createMessage("")  
self.progress = QProgressBar()
self.progress.setMaximum(10)
self.progress.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)  # stworzenie progress bara
'''


'''
alias_index
Wyciąga poprawną nazwę kolumny atrybutów ze słownika. Zwraca numeryczny index kolumny
'''

'''
create_ERRORS_DICT
Tworzy strukturę słownika z błędami
'''

'''
check_for_NULLS
Sprawdza czy wartość odpowiednich atrybutów i funkcji jest NULL. 
'''

'''
check_zapas_intersects_kabel
Sprawdza, czy zapas znajduje się na kablu
'''

'''
check_mufa
Sprawdza, czy pola nazwa i specyfikacja są odpowiednio wypełnione, oraz czy mufa znajduje się w odpowiedniej odległości
od studni lub słupa
'''

'''
check_typ_wlasnosci
Sprawdza, czy właścicel i typ własności warstw do siebie pasują
'''

'''
check_budynek
Sprawdza, czy obiekty z warstwy budynków są poligonami. Jeśli nie są, sprawdza, czy są zamkniętą polilinią
'''

'''
check_kabel_endpoints
Sprawdza, czy na końcówkach kabla znajduje się mufa lub szafka
'''

'''
check_nazwa_duplicates
Sprawdza, czy w atrybucie nazwy nie ma powtarzającuch się wartości
'''

'''
check_duplicate_geometries
Sprawdza, czy w warstwie nie ma obiektów o tej samej geometrii
'''

'''
write_results
Wpisuje błędy z errors do pliku wskazanego w UI
'''

'''
add_attribute_fields
Dodaje kolumnę z atrybutem do warstwy
'''

'''
add_error_columns
Dodaje kolumny z błędami do warstw. Po stworzeniu funkcji z nowym sprawdzeniem należy dodać tutaj fragment kodu, 
by warstwa miała kolumnę na nowy błąd. Nazwę tego błędu należy wpisać do not_NULL_errors
'''

'''
error_key_handler
Wpisuje wartość z ERRORS_DICT na odpowiednie miejsce w warstwie błędu
'''

'''
populate_error_columns
Wpisuje błędy z ERRORS_DICT i błędy wartości NULL do warstw błędów
'''

'''
update_progress_bar
Posuwa progress bar o wartość 1 i nadaje mu wiadomość. Długość progress bara progress.setValue musi być wcześniej 
ustalona, np. liczba warstw czy obiektów w iteracji.
'''

'''
delete_empty_error_columns
Usuwa kolumny na błędy, do któych nie wpisano żadnego błędu (są tam same wartości NULL)
'''

'''
for box in layer_patterns:
automatyczne wybranie warstw
'''

'''
create_error_layers
Tworzy warstwy wirtualne na podstawie zebranych błędów i ustawia im style i etykiety
'''

'''
find_and_insert_layer
Wstawia warstwę bezpośrednio pod warstwę źródłową w drzewie warstw
'''
