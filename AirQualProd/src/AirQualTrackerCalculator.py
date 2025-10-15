import datetime
import sqlite3

conn = sqlite3.connect("AirQuality.db")
editing_id: int | None = None

time = datetime.datetime.now()

Pollutants = ("O3", "PM2.5", "PM10", "CO", "SO2", "NO2")
AQIChart = {"Good":[0,50], "Moderate":[51,100], "USG":[101,150], "Unhealthy":[151,200], "VeryUnhealthy":[201,300],"Hazardous":[301]}
AQBPs = {"Good":        {"PM2.5":(0.0, 9.0),"PM10":(0, 54),"CO":(0.0, 4.4),"SO2":(0, 35),"NO2":(0, 53),"O3":(0.0000, 0.054)},
        "Moderate":     {"PM2.5":(9.1, 35.4),"PM10":(55, 154),"CO":(4.5, 9.4),"SO2":(36, 75),"NO2":(54, 100), "O3":(0.055,0.070)},
        "USG":          {"PM2.5":(35.5, 55.4),"PM10":(155, 254),"CO":(9.5, 12.4),"SO2":(76, 185),"NO2":(101, 360),"O3":(0.071, 0.085)},
        "Unhealthy":    {"PM2.5":(55.5, 125.4),"PM10":(255, 354),"CO":(12.5, 15.4),"SO2":(186, 304),"NO2":(361, 649),"O3":(0.086, 0.105)},
        "VeryUnhealthy":{"PM2.5":(125.5, 225.4),"PM10":(355, 424),"CO":(15.5, 30.4),"SO2":(305, 604),"NO2":(650, 1249),"O3":(0.106, 0.200)},
        "Hazardous":    {"PM2.5":225.5,"PM10":425,"CO":30.5,"SO":605,"NO2":1250,"O3":0.201}}


Pol_Index = lambda Ih, Il, BPh, BPl, Cp : ((((Ih - Il) / (BPh - BPl)) * (Cp - BPl)) + Il)


# third
def OzoneCalc(*, Status, Elem, Gas_Amount, Loc, Getting_Updated):
            

    if not Status == "Hazardous":
        X = Pol_Index(AQIChart[Status][1], AQIChart[Status][0], AQBPs[Status][Elem][1], AQBPs[Status][Elem][0], Gas_Amount)
        Final_Index_Answer = round(X)
            
    else:
        Pol_Index_Hazard = ((AQIChart[Status][0] / AQBPs[Status][Elem][0]) * (Gas_Amount - AQBPs[Status][Elem][0])) + AQIChart[Status]
        Final_Index_Answer = round(Pol_Index_Hazard)
    
    
    
    if Getting_Updated > 0:
        CurrentDate = ""
        with open("AirIndex.txt", "r") as file:
            air_quality_records = file.readlines()
            
            for i, record in enumerate(air_quality_records):
                fields = record.strip().split("#")          #Splitting the data to get the date, AQI, status, and pollutant
                CurrentDate = fields[0]
                if i == (Getting_Updated-1):
                    air_quality_records[i] = f"{fields[0]}#{Final_Index_Answer}#{Status}#{Elem}#{Loc}\n"
                    break
                
            with open("AirIndex.txt", "w") as file:
                file.writelines(air_quality_records)
        
        return {
            "index": Final_Index_Answer, 
            "status": Status, 
            "DateTime": CurrentDate,
            "Pollutant": Elem,
            "Location": Loc,
            "ID": Getting_Updated
        }
    
    else:
        with open("AirIndex.txt", "a") as F:

            Text = (f"{time.strftime('%Y-%m-%d')}#{Final_Index_Answer}#{Status}#{Elem}#{Loc}") + "\n"
            F.write(Text)
        
        health_messages = {
            "Good": "Air quality is satisfactory.",
            "Moderate": "Air quality is acceptable. Sensitive groups should consider limiting exposure.",
            "USG": "Unhealthy for Sensitive Groups. Limit prolonged outdoor exertion.",
            "Unhealthy": "Everyone may begin to experience health effects.",
            "VeryUnhealthy": "Health warnings of emergency conditions.",
            "Hazardous": "Health alert: everyone may experience serious effects."
        }


        return {"index": Final_Index_Answer, 
                "status": Status, 
                "health_effect": health_messages.get(Status, "No data available"),
                "DateTime": time.strftime('%Y-%m-%d'),
                "Pollutant": Elem,
                "Location": Loc
                }
        


# second
def O3Status_Report(*, Element, CL, OT, Updated):
    Type = Pollutants[Element]
    OzoneTracker = round(OT, 3)
    if OzoneTracker >= AQBPs["Good"][Type][0] and OzoneTracker <= AQBPs["Good"][Type][1]:
        return OzoneCalc(Status = "Good", Elem= Type, Gas_Amount= OzoneTracker, Loc= CL, Getting_Updated= Updated)

    elif OzoneTracker <= AQBPs["Moderate"][Type][1]:
        return OzoneCalc(Status = "Moderate", Elem= Type, Gas_Amount= OzoneTracker, Loc= CL, Getting_Updated= Updated)

    elif OzoneTracker <= AQBPs["USG"][Type][1]:
        return OzoneCalc(Status = "USG", Elem= Type, Gas_Amount= OzoneTracker, Loc= CL, Getting_Updated= Updated)

    elif OzoneTracker <= AQBPs["Unhealthy"][Type][1]:
        return OzoneCalc(Status = "Unhealthy", Elem= Type, Gas_Amount= OzoneTracker, Loc= CL, Getting_Updated= Updated)

    elif OzoneTracker <= AQBPs["VeryUnhealthy"][Type][1]:
        return OzoneCalc(Status = "VeryUnhealthy", Elem= Type, Gas_Amount= OzoneTracker, Loc= CL, Getting_Updated= Updated)
    
    else:
        return OzoneCalc(Status = "Hazardous", Elem =Type,Gas_Amount= OzoneTracker,Loc= CL, Getting_Updated= Updated)
    
    
# first  
def create(*, ElementChoice = 0,current_location="", OT = 0):
    
    if ElementChoice <5 and ElementChoice>(-1):
        return O3Status_Report(Element= ElementChoice, CL= current_location, OT = OT, Updated = 0)


 
def update(*, year=0, month=0, day=0, gas_amount=0.0, newElement=0, location=""):
    try:
        get_stmt = """
        SELECT * FROM AirTrackerDB
        """
        rows = conn.execute(get_stmt).fetchall()

        for index, row in enumerate(rows):
            id_, day_recorded, pollutant, AirIndex, status, loc = row
            date_parts = day_recorded.strip().split("-")
            
            
            if int(date_parts[0]) == year and int(date_parts[1]) == month and int(date_parts[2]) == day:                 
                
                
                if newElement >-1 and newElement <6:
                    return O3Status_Report(Element= newElement, OT = gas_amount, CL= location, Updated= id_)
                    
                break
        
        else:
            print("No matching record found for the given date.")
    
    except ValueError:
        print("Invalid input. Please enter numeric values for year, month, day, and pollutants amount.")
    except Exception as e:
        print(f"An error occurred: {e}")


    
            
