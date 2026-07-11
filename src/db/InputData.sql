SET search_path TO MiniMundo;

INSERT INTO Building (name, type, adress) VALUES 
    ('Campus Anglo', 'Administrative and Academic', 'Rua Gomes Carneiro Nº 1'), 
    ('Campus ||', 'Academic', 'Rua Almirante Barroso Nº 1202');


INSERT INTO Room (building, room) VALUES 
    ('Campus Anglo', 337), 
    ('Campus Anglo', 220), 
    ('Campus Anglo', 342), 
    ('Campus ||', 140), 
    ('Campus ||', 210), 
    ('Campus ||', 215);

INSERT INTO Category (category, description) VALUES 
    ('Computers', 'Items related to computing, such as laptops, desktops, and peripherals.'),
    ('Furniture', 'Items related to furniture, such as chairs, desks, and tables.'),
    ('Electronics', 'Items related to electronics, such as TVs, audio equipment, and cameras.'),
    ('Tools', 'Items related to tools, such as hammers, screwdrivers, and drills.');


INSERT INTO Items (type, name, dateOfAcquisition, status, description) VALUES
    (1, 'Desktop Dell OptiPlex 3000',        '2021-03-15', 'active', 'Desktop com Intel Core i5-12500, 8GB RAM DDR4, 256GB SSD, Win11 Pro'),
    (1, 'Notebook Lenovo IdeaPad 3',         '2022-06-20', 'active', 'Notebook 15.6pol., Intel Core i3-1115G4, 8GB RAM, 256GB SSD'),
    (1, 'Servidor HP ProLiant DL20 Gen10',   '2020-01-10', 'active', 'Servidor rack 1U, Xeon E-2224, 16GB ECC RAM, 2x1TB HDD RAID1'),
    (1, 'Tablet Samsung Galaxy Tab A8',      '2023-02-14', 'active', 'Tablet 10.5pol., 32GB, Wi-Fi + 4G, capa protetora inclusa'),
    (1, 'Notebook Apple MacBook Air M1',     '2022-11-30', 'active', 'MacBook Air chip M1, 8GB RAM unificada, 256GB SSD, cor cinza espacial'),
    (1, 'Desktop Positivo Master D570S',     '2019-08-05', 'active', 'Desktop Celeron J4005, 4GB RAM, 500GB HDD, teclado e mouse USB'),
    (2, 'Mesa de Reunião Oval 10 Lugares',   '2018-05-20', 'active', 'Mesa oval em MDF 25mm, revestimento amadeirado, capacidade 10 pessoas'),
    (2, 'Conjunto 10 Cadeiras Estofadas',    '2018-05-20', 'active', '10 cadeiras giratórias com encosto alto, estofado em couro sintético preto'),
    (2, 'Quadro Branco Magnético 2x1m',      '2020-09-01', 'active', 'Quadro branco magnético, moldura alumínio, inclui 4 pincéis e apagador'),
    (2, 'Birô Executivo em L com Gavetas',   '2017-03-12', 'active', 'Birô em L, tampo MDF 30mm, 3 gavetas com chave, acabamento wengue'),
    (2, 'Mesa Dobrável Portátil 1,8m',       '2021-07-08', 'active', 'Mesa dobrável, estrutura aço galvanizado, tampo HDPE, carga máx. 100kg'),
    (3, 'Projetor Epson PowerLite X49',      '2020-04-15', 'active', 'Projetor 3600 lumens, resolução XGA 1024x768, HDMI/VGA, lâmpada 10000h'),
    (3, 'Projetor BenQ MH733',               '2021-09-22', 'active', 'Projetor Full HD 1080p, 4000 lumens, AutoFocus, HDMI/USB, bolsa inclusa'),
    (3, 'Smart TV Samsung Crystal 55"',      '2022-01-18', 'active', 'Smart TV 55pol. 4K UHD, Tizen OS, Wi-Fi, 3x HDMI, 2x USB, suporte incluso'),
    (3, 'Câmera de Segurança Intelbras VIP', '2020-06-30', 'active', 'Câmera IP 1080p, visão noturna 30m, IP66, PoE, lente 2.8mm'),
    (3, 'Câmera DSLR Canon EOS Rebel SL3',  '2021-12-05', 'active', 'Câmera 24.1MP, lente EF-S 18-55mm STM, gravação 4K, Wi-Fi/Bluetooth'),
    (3, 'Ar-Condicionado Split Inverter 18k','2019-11-20', 'active', 'Split 18000 BTU/h, inverter, Wifi, controle remoto, instalação inclusa, 220V'),
    (4, 'Kit Ferramentas Tramontina 42pç',   '2020-02-28', 'active', 'Kit com chaves de fenda, philips, alicates, martelo, trena e nível'),
    (4, 'Furadeira de Impacto Bosch GSB 13', '2021-04-10', 'active', 'Furadeira 650W, 220V, 13mm, mandril auto-travante, maleta plástica inclusa'),
    (4, 'Kit Medição e Nivelamento Laser',   '2022-08-15', 'active', 'Kit com trena laser 50m, nível digital 4 linhas, esquadro 60cm e bolsa');


INSERT INTO FixedRoomItem (item, building, room) VALUES
    (1,  'Campus Anglo', 337),
    (3,  'Campus ||',   215),
    (7,  'Campus Anglo', 220),
    (9,  'Campus Anglo', 342),
    (12, 'Campus ||',   140),
    (14, 'Campus ||',   210),
    (15, 'Campus ||',   215);


INSERT INTO FixedBuildingItem (item, building) VALUES
    (2,  'Campus Anglo'),
    (6,  'Campus Anglo'),
    (8,  'Campus ||'),
    (10, 'Campus ||'),
    (17, 'Campus ||');


INSERT INTO Ocurrences (tag, date, time, type, description) VALUES

    -- tag 1 | Desktop Dell OptiPlex 3000 | final: active
    (1, '2021-03-15', '08:00:00', 'bought',             'Item adquirido e incorporado ao patrimônio da universidade'),
    (1, '2022-05-10', '09:00:00', 'maintenance',        'CPU com superaquecimento constante, encaminhada para reparo técnico'),
    (1, '2022-05-20', '14:30:00', 'return maintenance', 'Pasta térmica substituída e sistema operacional reinstalado'),

    -- tag 2 | Notebook Lenovo IdeaPad 3 | final: active
    (2, '2022-06-20', '08:00:00', 'bought',             'Item adquirido e incorporado ao patrimônio da universidade'),
    (2, '2023-06-15', '11:30:00', 'found',              'Item localizado durante auditoria patrimonial de junho/2023'),

    -- tag 3 | Servidor HP ProLiant DL20 | final: active
    (3, '2020-01-10', '08:00:00', 'bought',             'Item adquirido e incorporado ao patrimônio da universidade'),
    (3, '2021-03-01', '08:00:00', 'maintenance',        'Fonte de alimentação redundante com defeito, encaminhada para assistência HP'),
    (3, '2021-03-15', '16:30:00', 'return maintenance', 'Fonte redundante substituída, servidor testado e retornou em pleno funcionamento'),
    (3, '2023-08-05', '09:00:00', 'permission to travel','Encaminhado ao datacenter principal para atualização de firmware'),
    (3, '2023-08-10', '17:00:00', 'return from travel', 'Servidor retornou após atualização concluída, RAM expandida para 32GB'),

    -- tag 4 | Tablet Samsung Galaxy Tab A8 | final: traveling
    (4, '2023-02-14', '08:00:00', 'bought',              'Item adquirido e incorporado ao patrimônio da universidade'),
    (4, '2024-03-20', '10:00:00', 'permission to travel','Emprestado ao departamento de extensão para evento externo, previsão 15 dias'),

    -- tag 5 | Notebook Apple MacBook Air M1 | final: traveling
    (5, '2022-11-30', '08:00:00', 'bought',              'Item adquirido e incorporado ao patrimônio da universidade'),
    (5, '2023-11-10', '14:00:00', 'maintenance',         'Teclado com 3 teclas travadas, encaminhado para reparo na assistência Apple'),
    (5, '2023-11-25', '10:30:00', 'return maintenance',  'Teclado substituído integralmente, dispositivo retornou em perfeito estado'),
    (5, '2024-02-15', '09:00:00', 'permission to travel','Cedido ao coordenador para uso em conferência internacional em São Paulo'),

    -- tag 6 | Desktop Positivo Master D570S | final: maintenance
    (6, '2019-08-05', '08:00:00', 'bought',             'Item adquirido e incorporado ao patrimônio da universidade'),
    (6, '2022-10-05', '10:00:00', 'maintenance',        'HD com setores defeituosos causando travamentos, encaminhado para substituição'),
    (6, '2022-10-20', '15:00:00', 'return maintenance', 'HD substituído por SSD 240GB, desktop reformatado com imagem padrão da TI'),
    (6, '2024-04-01', '09:00:00', 'maintenance',        'Placa-mãe com queima parcial detectada, aguardando orçamento de reparo'),

    -- tag 7 | Mesa de Reunião Oval 10 Lugares | final: active
    (7, '2018-05-20', '08:00:00', 'bought',             'Item adquirido e incorporado ao patrimônio da universidade'),

    -- tag 8 | Conjunto 10 Cadeiras Estofadas | final: active
    (8, '2018-05-20', '08:30:00', 'bought',             'Item adquirido e incorporado ao patrimônio da universidade'),
    (8, '2022-03-10', '14:00:00', 'found',              'Conjunto localizado durante auditoria patrimonial do 1º semestre/2022'),

    -- tag 9 | Quadro Branco Magnético 2x1m | final: active
    (9, '2020-09-01', '08:00:00', 'bought',             'Item adquirido e incorporado ao patrimônio da universidade'),
    (9, '2023-06-15', '11:45:00', 'found',              'Item localizado durante auditoria patrimonial de junho/2023'),

    -- tag 10 | Birô Executivo em L com Gavetas | final: maintenance
    (10, '2017-03-12', '08:00:00', 'bought',            'Item adquirido e incorporado ao patrimônio da universidade'),
    (10, '2024-03-15', '10:00:00', 'maintenance',       'Trilho da gaveta inferior quebrado e fechadura com defeito, aguardando peça'),

    -- tag 11 | Mesa Dobrável Portátil 1,8m | final: active
    (11, '2021-07-08', '08:00:00', 'bought',             'Item adquirido e incorporado ao patrimônio da universidade'),
    (11, '2023-10-05', '08:30:00', 'permission to travel','Cedida para evento externo da Pró-Reitoria de Extensão, prazo de 10 dias'),
    (11, '2023-10-15', '17:00:00', 'return from travel', 'Mesa retornou em bom estado após uso no evento, estrutura sem danos'),

    -- tag 12 | Projetor Epson PowerLite X49 | final: active
    (12, '2020-04-15', '08:00:00', 'bought',             'Item adquirido e incorporado ao patrimônio da universidade'),
    (12, '2022-11-01', '09:00:00', 'maintenance',        'Lâmpada queimada antes da vida útil estimada, encaminhada para troca'),
    (12, '2022-11-10', '16:00:00', 'return maintenance', 'Lâmpada substituída por original Epson, projetor calibrado e testado'),
    (12, '2023-06-15', '10:30:00', 'found',              'Item localizado durante auditoria patrimonial de junho/2023'),

    -- tag 13 | Projetor BenQ MH733 | final: lost
    (13, '2021-09-22', '08:00:00', 'bought',              'Item adquirido e incorporado ao patrimônio da universidade'),
    (13, '2023-02-10', '09:00:00', 'permission to travel','Cedido para apresentação externa no auditório do Centro de Convenções'),
    (13, '2024-01-15', '14:00:00', 'lost',               'Item não devolvido após prazo; contato com responsável sem sucesso'),

    -- tag 14 | Smart TV Samsung Crystal 55" | final: maintenance
    (14, '2022-01-18', '08:00:00', 'bought',             'Item adquirido e incorporado ao patrimônio da universidade'),
    (14, '2023-05-20', '11:00:00', 'maintenance',        'Tela com cluster de pixels mortos na região central, enviada para diagnóstico'),
    (14, '2023-05-30', '16:00:00', 'return maintenance', 'Painel substituído em garantia pelo fornecedor, TV retornou com tela nova'),
    (14, '2024-04-10', '10:00:00', 'maintenance',        'Placa de vídeo com defeito intermitente, enviada para assistência técnica'),

    -- tag 15 | Câmera de Segurança Intelbras VIP | final: active
    (15, '2020-06-30', '08:00:00', 'bought',             'Item adquirido e incorporado ao patrimônio da universidade'),

    -- tag 16 | Câmera DSLR Canon EOS Rebel SL3 | final: active
    (16, '2021-12-05', '08:00:00', 'bought',              'Item adquirido e incorporado ao patrimônio da universidade'),
    (16, '2023-09-01', '08:00:00', 'permission to travel','Emprestada à Comunicação Social para cobertura fotográfica de evento institucional'),
    (16, '2023-09-10', '18:00:00', 'return from travel',  'Câmera retornou em bom estado, memória formatada e bateria recarregada'),

    -- tag 17 | Ar-Condicionado Split Inverter 18k | final: maintenance
    (17, '2019-11-20', '08:00:00', 'bought',             'Item adquirido e incorporado ao patrimônio da universidade'),
    (17, '2021-12-10', '09:00:00', 'maintenance',        'Gás R410A em baixa pressão, rendimento comprometido, enviado para recarga'),
    (17, '2021-12-20', '14:00:00', 'return maintenance', 'Gás recarregado, filtros limpos e drenagem desobstruída, retornou funcionando'),
    (17, '2024-03-05', '10:00:00', 'maintenance',        'Compressor com ruído metálico anormal, encaminhado para diagnóstico especializado'),

    -- tag 18 | Kit Ferramentas Tramontina 42pç | final: active
    (18, '2020-02-28', '08:00:00', 'bought',             'Item adquirido e incorporado ao patrimônio da universidade'),

    -- tag 19 | Furadeira de Impacto Bosch GSB 13 | final: active
    (19, '2021-04-10', '08:00:00', 'bought',             'Item adquirido e incorporado ao patrimônio da universidade'),
    (19, '2023-07-20', '09:00:00', 'maintenance',        'Mandril com travamento intermitente impossibilitando troca de broca'),
    (19, '2023-07-25', '16:30:00', 'return maintenance', 'Mandril substituído por original Bosch, furadeira testada e retornou funcionando'),

    -- tag 20 | Kit Medição e Nivelamento Laser | final: lost
    (20, '2022-08-15', '08:00:00', 'bought',              'Item adquirido e incorporado ao patrimônio da universidade'),
    (20, '2023-08-15', '14:00:00', 'permission to travel','Cedido a funcionário para levantamento em campo no campus Capão do Leão'),
    (20, '2023-12-01', '10:00:00', 'lost',               'Não devolvido após múltiplas notificações, declarado perdido após 3 meses');