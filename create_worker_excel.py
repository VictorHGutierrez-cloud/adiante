from openpyxl import Workbook


RAW_DATA = """Ontop Worker ID\tNome\tEmail
CR074588\tAbigail Gusto\tabbygusto@gmail.com
CR074703\tAdani Camila Rodriguez Wateima\tadanicamila@gmail.com
CR074542\tAdrian Samantha Animas\tsamantha.z@gocreatorgroup.com
CR074668\tAlexandra Madalina Velicu\talexandrave88@gmail.com
CR074654\tAlexandrei Abas\talexandreiabas20@gmail.com
CR074447\tAlison Andrea Hernandez Morales\talisonhdulcem1991@gmail.com
CR074592\tAljone Cap-atan\tbbajcapatan@gmail.com
CR074580\tAna Maria Machado Botero\tmachadoanamb@hotmail.com
CR074466\tAna María Rojas Reyes\tana.r@gocreatorgroup.com
CR074596\tAnastasia Peradze\tanastasia.p@gocreatorgroup.com
CR074492\tAngela Rose Sausa\tangelarosesausa24@gmail.com
CR074959\tAngelo Alejandro Martinez Mendez\tangelo02208@gmail.com
CR074511\tAni Tsitsishvili\tananocicishvili@gmail.com
CR074425\tAnn Marielle Villahermosa\tannvee082791@gmail.com
CR074575\tAnna Jean Cap-atan\tannajean.c@clips4sale.com
CR074955\tAnna Marielle Palamos\tmariellepalamos@gmail.com
CR074522\tAnne Mariella Gabriel\tallygabriel1698@gmail.com
CR074618\tAnnie Marie Jennifer Mongao\taanniemongao@gmail.com
CR074558\tAnthony Pastorfide\ttony.p@gocreatorgroup.com
CR074520\tArni Enrique Garcia Hernandez\tarni.h@gocreatorgroup.com
CR074586\tArturo IV Borromeo\tarturoborromeoiv@gmail.com
CR074291\tBeka Rogava\trogtherion@gmail.com
CR074446\tBenjamin Cuaderno\tbcuadernojr@gmail.com
CR074544\tBernadette Jocson\tbadethjocson@gmail.com
CR075057\tBoris Bagashvili\tbukachu9@gmail.com
CR075145\tBrian Carlo Natividad\tbctnatividad@gmail.com
CR074477\tCamila Castillo\tcamicasti4t@hotmail.com
CR074614\tCamille Aloot\tcmdcaloot@gmail.com
CR074691\tCAMILO ANDRES SANTANA LUNA\tcamilonejy@gmail.com
CR074549\tCamilo Gomez Diaz\tcamilo.d@gocreatorgroup.com
CR074504\tCarlamagne Joy Datulayta\tcarlamagnedatulayta@gmail.com
CR074499\tChloe Anne Cruz\tchloe.c@gocreatorgroup.com
CR074489\tChristine Rose Dahilan\tchristinedahilan@gmail.com
CR074490\tCristian David Rojas Romero\trojascristian437@gmail.com
CR074582\tDamjhova Josue Padron Villalobos\tdamjhova.p@gocreatorgroup.com
CR074606\tDaniel Esteban Ortiz Coy\tdanielesteban.c@gocreatorgroup.com
CR074476\tDaniela Hoyos\tdaniela.h@gocreatorgroup.com
CR075215\tDavid Jason Villareal\tdavidjasonv@gmail.com
CR074602\tDavid Tateshvili\tdavid.t@gocreatorgroup.com
CR075058\tDavit Geleishvili\tdatogele@gmail.com
CR074472\tDiego Antonio José De la Cruz De la Hoz\tdiego.d@gocreatorgroup.com
CR074658\tEduard Joseph Liggayu\teduard.l@gocreatorgroup.com
CR074698\tElene Gotsiridze\telene.g@gocreatorgroup.com
CR074493\tEloisa Almonte\teloisa.o@gocreatorgroup.com
CR074956\tEsmeralda Garcia\tmhae.garcia873@gmail.com
CR074731\tFloyd Nixon Amago\tfloyd.a@gocreatorgroup.com
CR074600\tGilbert Sanchez\tgilbertsanchez198865@gmail.com
CR074700\tGuillermo Laroco\tgillaroco@gmail.com
CR075333\tHakob Hakobyan\thakobvhakobyan@gmail.com
CR074981\tHarley Alexis Chua\tharley.c@gocreatorgroup.com
CR074594\tHarmony Posas\tharmonyposas08@gmail.com
CR074514\tIrakli Chikvaidze\tiraklichikvaidze26@gmail.com
CR074448\tIris Magdalene De Lara\tiris.d@gocreatorgroup.com
CR075139\tIsabella Benitez\tisabenitez_94@hotmail.com
CR074419\tJavier Alberto Ochoa Breijo\tjavierochoabreijo@gmail.com
CR075103\tJB Joseph\tjbbongcawiljoseph@gmail.com
CR074512\tJeofferzon Gonzales\tjeofferzon@gmail.com
CR074508\tJeremiah Sarroca\tjeremiah.s@gocreatorgroup.com
CR074969\tJesmond Anthony Carlo Feliciano\tanthonycarlo.feliciano@gmail.com
CR074730\tJessica Chrishna Lacuarta\tjessicachrishnalacuarta@gmail.com
CR074669\tJessika Carolina Lorduy Restrepo\tjessika.r@gocreatorgroup.com
CR074876\tJoanne Cayabyab\tjoannecayabyab95@gmail.com
CR074581\tJohn Cris Paquibot\tjohncris.p@csuconsultants.com
CR074958\tJomuel Steven Sarria\tjomsteve@gmail.com
CR074529\tJonathan Agudelo Mendez\tjonathan11072001@gmail.com
CR074524\tJonelle Balbin\tjonelle.b@gocreatorgroup.com
CR074587\tJonesa Andrada\tjonesandrd@gmail.com
CR074591\tJoniel Martinez\tjoniel.m@gocreatorgroup.com
CR075138\tJosephine Reyes\tdyosifinreyes@gmail.com
CR074623\tJoshua Ningasca\tjningasca15@gmail.com
CR074711\tJuan Camilo Rodriguez Rodriguez\tbarxxeii@gmail.com
CR074422\tjuan david puentes carvajal\tjuandavid.r@gocreatorgroup.com
CR074536\tJuan Felipe Masmela Habib\tjufemaha04@gmail.com
CR074531\tJuan Manuel Romero\tjuanmromer1@gmail.com
CR074495\tJuan Michay Molinari\tmichay1@hotmail.com
CR074593\tJulie Anne Casil\tcasiljulieanne@gmail.com
CR074621\tJulius Cesar Rabelista\tjulius.r@csuconsultants.com
CR074574\tJustine Hechanova\tjustinehechanova47@gmail.com
CR075440\tJustine Reb Eloisa Estrada\tjustine.e@gocreatorgroup.com
CR074548\tKaren Viviana Díaz Durán\tkaren.d@gocreatorgroup.com
CR075462\tKeen Francis Catindig\tgoodgamewellplayed876@gmail.com
CR074475\tKrisha David\tkrishadvd@gmail.com
CR074615\tLester John Punzalan\tlesterpunzalanrn@icloud.com
CR074554\tLevan Iobashvili\tlevan.l@gocreatorgroup.com
CR074516\tLevani Arabuli\tlevan.a@gocreatorgroup.com
CR074506\tLorianne Datuin\tdatuinlorianne@gmail.com
CR074738\tMae Ornopia\tmae.o@gocreatorgroup.com
CR075318\tMaria Dominique Escano\tmaria.e@gocreatorgroup.com
CR074444\tMaria Paulina Arrieta Sierra\tmaria.a@gocreatorgroup.com
CR074314\tMariam Nutsubidze\tnutsubidzemariam92@gmail.com
CR074604\tMarie Rosette Tabalba\tmariette.tabalba@gmail.com
CR074573\tMariolle Clypsy Raymundo\tmclypsyraymundo@gmail.com
CR074487\tMark Angelo Ramos\tmark.r@gocreatorgroup.com
CR074509\tMark Ronald Villamor\tmark.v@gocreatorgroup.com
CR074468\tMarly Julieth Pineda Collazos\tjuliethpincoll@gmail.com
CR074892\tMartin Andres Pineda Orduz\tmartinindigo27@gmail.com
CR074488\tMary Jane Mula\tmaryjanemula14@gmail.com
CR074541\tMaryin Cano Rosero\tmaryincano17@gmail.com
CR074482\tMateo Zambrano Pereira\tmateo.p@gocreatorgroup.com
CR074713\tMay Anne Cabada\tmayannecabada@gmail.com
CR075118\tMayerli Andrea Ramirez Roa\tandrearamirez6277@gmail.com
CR074819\tMelisa Foronda Ortiz\tmelisa.foronda.ortiz@gmail.com
CR074561\tMerrywin Ehmanuelle Regis\tmerrywin.r@csuconsultants.com
CR074343\tMicah Joan David\tmicah.d@gocreatorgroup.com
CR074478\tMike Reger\tregerrr@googlemail.com
CR074595\tNathaniel Joseph Ferrer\tnathaniel.f@gocreatorgroup.com
CR074479\tNelbert Pendolas\tnelbert.p@gocreatorgroup.com
CR075155\tNikola Pribisova\tnikola.pribisova@gmail.com
CR074327\tNikoloz Guzarauli\tnika.guzarauli@gmail.com
CR074622\tNodari Tsitskhvaia\tjerry.t@gocreatorgroup.com
CR074308\tOleg Borodin\toleg.borodin.dev@gmail.com
CR074725\tOleksii Pohosian\texterminatus228228@gmail.com
CR074442\tOtari Akhaladze\totoaxaladze@gmail.com
CR074709\tPaulina Henao Pinzon\tpaulinahenao34@gmail.com
CR074902\tPaulo Cesar Gonzalez Carvajal\tpaulocesar.c@gocreatorgroup.com
CR074611\tPetterson Jose Rada Campos\tpetterson.rada@gmail.com
CR074613\tReymark Gloria\treymembermegloria7@gmail.com
CR074572\tRiz Julice Molina\trizjulice.m@clips4sale.com
CR074682\tRodrigo Jr La Torre\trodrigo.latorre3@gmail.com
CR074650\tRonald Allan Pascua\traphpascua1127@gmail.com
CR075051\tRonald Mata\tronaldmata1993@gmail.com
CR074585\tRose Antonette Gonzales\tnettexojung@gmail.com
CR074914\tSantiago Martinez\tsantiagomartinez1m@gmail.com
CR074978\tSergio Alejandro Vivas Castillo\tsergio7user@gmail.com
CR074996\tSergio Enrique Poveda Parra\tsergioe.povedap@gmail.com
CR074601\tSergio Ivan Peña Garzon\tsergio.g@gocreatorgroup.com
CR074702\tSheibelle Dela Cruz\tsheibelle.d@gocreatorgroup.com
CR074579\tSherlyn Stacy Leon Roman\tsherlyn.s@gocreatorgroup.com
CR074797\tSimon Sanchez Fernandez\tsimon9522@gmail.com
CR075061\tsopio sharangia\tsharangiasof@gmail.com
CR074783\tSue-An Lad de Leon\tsueanlad.deleon@gmail.com
CR074449\tSusette Ines Nieto Villarreal\tsueinv@gmail.com
CR074315\tSviatoslav Galkin\tgalkin.svyatoslav@gmail.com
CR074513\tTamar Koberidze\ttamuka.k@gocreatorgroup.com
CR074470\tTania Katherine Diaz Garcia\ttania.g@gocreatorgroup.com
CR075125\tvaleria mendez\tvaleriamendez2001@hotmail.com
CR074612\tZely Pablico\tpablicozely@gmail.com
CR074525\tZurabi Andguladze\tzura.a@gocreatorgroup.com"""


def parse_rows(raw_text: str) -> list[list[str]]:
    rows = []
    for line in raw_text.strip().splitlines():
        columns = line.split("\t")
        if len(columns) != 3:
            raise ValueError(f"Linha inválida (esperado 3 colunas): {line!r}")
        rows.append(columns)
    return rows


def create_excel(output_file: str) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Trabalhadores"

    for row in parse_rows(RAW_DATA):
        ws.append(row)

    wb.save(output_file)


if __name__ == "__main__":
    create_excel("lista_trabalhadores.xlsx")
