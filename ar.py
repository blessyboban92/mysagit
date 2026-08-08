{% extends "base.html" %}
{% block styles %}
<style>
    body{
     background-color: #7FB3D5;
    }
    footer{
     background-color: #154360;
     color:white;
    }
    .form-treatmentcontainer {
           background-color:  #1F618D; /* Specify your desired background color */
           /* padding: 20px; /* Adjust the padding as needed */
           /* border-radius: 8px; */ 
            color:white;
       }
 .form-medicinecontainer {
           background-color: #1F618D;
           color: white;/* Specify your desired background color */
           
       }
    .form-consultationcontainer {
               background-color: #1F618D;
           color: white;/*

           padding: 50px; /* Adjust the padding as needed */
           border-radius: 8px; /* Optional: Add border radius for rounded corners */
       }
       .form_roga_rogi
       { background-color: #1F618D;
           color: white;
           border-radius: 8px; }
           .vertical-separator {
            border-left: 2px solid #1e0db8; /* Customize the color and width of the separator */
            height: 100%;
            position: absolute;
            left: 33.33%; /* Position the separator correctly */
            top: 0;
        }
        .position-relative {
            position: relative;
        }
</style>
{% endblock %}
{% block content %}
<h3 class="text-center alert alert-info"  style="background-color: #2980B9;color: #FFFFFF;">Consultation</h3>
<div class="container mt-3">
    {% for message in messages %}
    <p class="alert alert-success mt-3">{{message}}</p>
    {% endfor %}
</div>
        <form id="prescriptionform" method="post" action="{% url 'patientapp:add_prescription' %}" >
            {% csrf_token %}
            <div class="container mt-3" style="margin:0 auto;max-width: 95%; padding: 0 5px;" >
                <div class="col-md-12 form-consultationcontainer">
                    <div class="form-row">
                        <div class="form-group col-md-2">
                            <label for="prescription_number">Prescription NO:</label>
                            <input type="text" id="prescription_number" name="prescriptionno"
                                   value="{{ prescription_number }}" readonly style="width: 150px;">
                        </div>
                        <div class="form-group col-md-5">
                            <label for="cheifcomplaints">Presenting Complaints With onset and duration</label>
                            <textarea name="complaints" class="form-control" rows="5"
                                      placeholder="Specific reason/Primary symptoms that prompted to seek medication"
                                      type="text">{{ consultation.complaints }}</textarea>
                        </div>

                        <div class="form-group col-md-5">
                            <label for="presentmedicalhistory">Examination</label>
                            <textarea name="presentmedhis" class="form-control" rows="5"
                                      placeholder="Current health status,symptoms,duration of symptoms,recent illness,injuries e.tc"
                                      type="text">{{ consultation.presentmedhis }}</textarea>
                        </div>

                        <div class="form-group col-md-3">
                            <label for="pastmedicalhistory">Past Medical History:</label>
                            <textarea name="pastmedhis" class="form-control" rows="5"
                                      placeholder="patient has experienced in the past but may still be relevant to their current care"
                                      type="text">{{ consultation.pastmedhis }}</textarea>
                        </div>
                        <div class="form-group col-md-3">
                            <label for="pastsurgicalhistory">Past Surgical/Treatment History:</label>
                            <textarea name="pastsurghis" class="form-control" rows="5"
                                      placeholder="any past surgeries or medical treatments, along with their dates, reasons, and outcomes"
                                      type="text">{{ consultation.pastsurghis }}</textarea>
                        </div>
                        <div class="form-group col-md-6">
                            <label for="allergies">Medications,H/O surgery if any,H/O present complaints</label>
                            <textarea name="allergies" class="form-control" rows="5" placeholder="Type allergies if any"
                                      type="text">{{ consultation.allergies }}</textarea>
                        </div>
                        <!-- <div class="form-group col-md-3">
                            <label for="route">Investigation Result:</label>
                            <textarea name="investresult" class="form-control" placeholder="result of Investigation"
                                      type="text">{{ consultation.investresult }}</textarea>
                        </div>
                        <div class="form-group col-md-3">
                            <label for="route">Instruction for next visit:</label>
                            <textarea name="instruction" class="form-control" placeholder="comments/instructions if any"
                                      type="text">{{ consultation.instruction }}</textarea>
                        </div> -->
                    </div></div>
                  </div><br>
                        <h3 class="text-center alert alert-info"  style="background-color: #2980B9;color: #FFFFFF;">Roga Rogi Pareeksha 1</h3>
                        <div class="container mt-3" style="margin:0 auto;max-width: 95%; padding: 0 5px;" > 
                        <div class="col-md-12 form_roga_rogi">  
                            <div class="form-row">
                                <div class="form-group col-md-2">
                                    <label for="prakrithi">Prakrithi</label>
                                    <select id="prakrithi" name="prakrithi" class="form-control"  value="{{ consultation.prakrithi }}">
                                        <option value="" disabled selected>Select an option</option>
                                        <option value="V" {% if consultation.prakrithi == 'V' %}selected{% endif %}>V</option>
                                        <option value="P" {% if consultation.prakrithi == 'P' %}selected{% endif %} >P</option>
                                        <option value="K" {% if consultation.prakrithi == 'K' %}selected{% endif %} >K</option>
                                        <option value="VP" {% if consultation.prakrithi == 'VP' %}selected{% endif %} >VP</option>
                                        <option value="PK" {% if consultation.prakrithi == 'PK' %}selected{% endif %}>PK</option>
					 <option value="VK" {% if consultation.prakrithi == 'VK' %}selected{% endif %}>VK</option>
                                        <option value="VPK" {% if consultation.prakrithi == 'VPK' %}selected{% endif %}>VPK</option>
                                    </select>
                                </div>
                               
                                    <div class="form-group col-md-2">
                                        <label for="dhathu">Dhathu</label>
                                        <select id="dhathu" name="dhathu" class="form-control">
                                            <option value="" disabled selected>Select an option</option>
                                            <option value="Rasa" {% if consultation.dhathu == 'Rasa' %}selected{% endif %}>Rasa</option>
                                            <option value="Raktha" {% if consultation.dhathu == 'Raktha' %}selected{% endif %}>Raktha</option>
                                            <option value="Mamsa" {% if consultation.dhathu == 'Mamsa' %}selected{% endif %}>Mamsa</option>
                                            <option value="Meda" {% if consultation.dhathu == 'Meda' %}selected{% endif %}>Meda</option>
                                            <option value="Asti" {% if consultation.dhathu == 'Asti' %}selected{% endif %}>Asti</option>
                                            <option value="Majja" {% if consultation.dhathu == 'Majja' %}selected{% endif %}>Majja</option>
                                            <option value="Sukra" {% if consultation.dhathu == 'Sukra' %}selected{% endif %}>Sukra</option>
                                        </select>
                                    </div>
                                    
                                        <div class="form-group col-md-2">
                                            <label for="srothas">Srothas</label>
                                            <select id="srothas" name="srothas" class="form-control">
                                                <option value="" disabled selected>Select an option</option>
                                                <option value="Prana" {% if consultation.srothas == 'Prana' %}selected{% endif %}>Prana</option>
                                                <option value="udaka" {% if consultation.srothas == 'udaka' %}selected{% endif %}>Udaka</option>
                                                <option value="Anna" {% if consultation.srothas == 'Anna' %}selected{% endif %}>Anna</option>
                                                <option value="Mutra" {% if consultation.srothas == 'Mutra' %}selected{% endif %}>Mutra</option>
                                                <option value="Arthava" {% if consultation.srothas == 'Arthava' %}selected{% endif %}>Arthava</option>
                                            </select>
                                        </div>
                                       
                                            <div class="form-group col-md-2">
                                                <label for="satva">Satva</label>
                                                <select id="satva" name="satva" class="form-control">
                                                    <option value="" disabled selected>Select an option</option>
                                                    <option value="Stress">Stress</option>
                                                    <option value="1" {% if consultation.satva == '1' %}selected{% endif %}>1</option>
                                                    <option value="2" {% if consultation.satva == '2' %}selected{% endif %}>2</option>
                                                    <option value="3" {% if consultation.satva == '3' %}selected{% endif %}>3</option>
                                                    <option value="4" {% if consultation.satva == '4' %}selected{% endif %}>4</option>
                                                    <option value="5" {% if consultation.satva == '5' %}selected{% endif %}>5</option>
                                                    <option value="Pravara" {% if consultation.satva == 'Pravara' %}selected{% endif %}>Pravara</option>
                                                </select>
                                            </div>
                                           
                                                <div class="form-group col-md-2">
                                                    <label for="ahara">Ahara</label>
                                                    <select id="ahara" name="ahara" class="form-control">
                                                        <option value="" disabled selected>Select an option</option>
                                                        <option value="proper" {% if consultation.ahara == 'proper' %}selected{% endif %}>proper</option>
                                                        <option value="improper" {% if consultation.ahara == 'improper' %}selected{% endif %}>improper</option>
                                                        <option value="ekrasa" {% if consultation.ahara == 'ekrasa' %}selected{% endif %}>ekarasa</option>
                                                        <option value="Sarvarasa" {% if consultation.ahara == 'Sarvarasa' %}selected{% endif %}>Sarvarasa</option>
                                                        <option value="Late" {% if consultation.ahara == 'Late' %}selected{% endif %}>Late</option>
                                                        <option value="Veg" {% if consultation.ahara == 'Veg' %}selected{% endif %}>Veg</option>
                                                        <option value="Mixed" {% if consultation.ahara == 'Mixed' %}selected{% endif %}>Mixed</option>
                                                    </select>
                                                </div>
                                               
                                                    <div class="form-group col-md-2">
                                                        <label for="agni">Agni</label>
                                                        <select id="agni" name="agni" class="form-control">
                                                            <option value="" disabled selected>Select an option</option>
                                                            <option value="Thikshna" {% if consultation.agni == 'Thikshna' %}selected{% endif %}>Thikshna</option>
                                                            <option value="Manda" {% if consultation.agni == 'Manda' %}selected{% endif %}>Manda</option>
                                                            <option value="Sama" {% if consultation.agni == 'Sama' %}selected{% endif %}>Sama</option>
                                                            <option value="Vishama"{% if consultation.agni == 'Vishama' %}selected{% endif %} >Vishama</option>
                                                            <option value="IBS" {% if consultation.agni == 'IBS' %}selected{% endif %}>IBS</option>
                                                           
                                                        </select>
                                                    </div>
                                                   
                                                        <div class="form-group col-md-2">
                                                            <label for="nidra">Nidra</label>
                                                            <select id="nidra" name="nidra" class="form-control">
                                                                <option value="" disabled selected>Select an option</option>
                                                                <option value="Good" {% if consultation.nidra == 'Good' %}selected{% endif %}>Good</option>
                                                                <option value="Improper" {% if consultation.nidra == 'Improper' %}selected{% endif %}>Improper</option>
                                                                <option value="lessthan6hrs" {% if consultation.nidra == 'lessthan6hrs' %}selected{% endif %}>less than 6Hrs</option>
                                                                <option value="6-8hrs" {% if consultation.nidra == '6-8hrs' %}selected{% endif %}>6-8 hrs</option>
                                                                <option value=">8hrs" {% if consultation.nidra == '8hrs' %}selected{% endif %}>8hrs</option>
                                                                <option value="late" {% if consultation.nidra == 'late' %}selected{% endif %}>Late</option>
                                                            </select>
                                                        </div>
                                                       
                                                            <div class="form-group col-md-2">
                                                                <label for="sodhana">Sodhana</label>
                                                                <select id="sodhana" name="sodhana" class="form-control">
                                                                    <option value="" disabled selected>Select an option</option>
                                                                    <option value="Normal" {% if consultation.sodhana == 'Normal' %}selected{% endif %}>Normal</option>
                                                                    <option value="Consti." {% if consultation.sodhana == 'Consti.' %}selected{% endif %} >Consti.</option>
                                                                    <option value="loose" {% if consultation.sodhana == 'loose' %}selected{% endif %}>Loose</option>
                                                                    <option value="regular" {% if consultation.sodhana == 'regular' %}selected{% endif %}>Regular</option>
                                                                    <option value="irregular" {% if consultation.sodhana == 'irregular' %}selected{% endif %}>Irregular</option>
                                                                    <option value="ardis" {% if consultation.sodhana == 'ardis' %}selected{% endif %}>ARDis</option>
                                                                </select>
                                                            </div>
                                                          
                                                                <div class="form-group col-md-2">
                                                                    <label for="roga">Roga</label>
                                                                    <select id="roga" name="roga" class="form-control">
                                                                        <option value="" disabled selected>Select an option</option>
                                                                        <option value="V" {% if consultation.roga == 'V' %}selected{% endif %}>V</option>
                                                                        <option value="P" {% if consultation.roga == 'P' %}selected{% endif %}>P</option>
                                                                        <option value="K" {% if consultation.roga == 'K' %}selected{% endif %}>K</option>
                                                                        <option value="VP" {% if consultation.roga == 'VP' %}selected{% endif %}>VP</option>
                                                                        <option value="VK" {% if consultation.roga == 'VK' %}selected{% endif %}>VK</option>
                                                                        <option value="PK" {% if consultation.roga == 'PK' %}selected{% endif %}>PK</option>
                                                                        <option value="VPK" {% if consultation.roga == 'VPK' %}selected{% endif %}>VPK</option>
                                                                    </select>
                                                                </div>
                                                              
                                                                    <div class="form-group col-md-2">
                                                                        <label for="sadyatha">Sadyata</label>
                                                                        <select id="sadyatha" name="sadyatha" class="form-control">
                                                                            <option value="" disabled selected>Select an option</option>
                                                                            <option value="Susadya" {% if consultation.sadyatha == 'Susadya' %}selected{% endif %}>Susadya</option>
                                                                            <option value="Krchra S." {% if consultation.sadyatha == 'Krchra S.' %}selected{% endif %}>Krchra S.</option>
                                                                            <option value="Yapya" {% if consultation.sadyatha == 'Yapya' %}selected{% endif %}>Yapya</option>
                                                                            <option value="asadya" {% if consultation.sadyatha == 'asadya' %}selected{% endif %}>Asadya</option>
                                                                            <option value="Inflama." {% if consultation.sadyatha == 'Inflama.' %}selected{% endif %}>inflama.</option>
                                                                            <option value="Degen." {% if consultation.sadyatha == 'Degen.' %}selected{% endif %}>Degen.</option>
                                                                            <option value="Injury" {% if consultation.sadyatha == 'Injury' %}selected{% endif %}>Injury</option>
                                                                        </select>
                                                                    </div>                                                                                              
                                </div></div></div>
                                <br>
                                <h3 class="text-center alert alert-info"  style="background-color: #2980B9;color: #FFFFFF;">Roga Rogi Pareeksha 2</h3>
                                <div class="container mt-3" style="margin:0 auto;max-width: 95%; padding: 0 5px;" > 
                                <div class="col-md-12 form_roga_rogi">  
                                    <div class="form-row">
                                        <div class="form-group col-md-2">
                                            <label for="anemia">Anemia</label>
                                            <input type ="text" name="anemia" id="anemia" value="{{ consultation.anemia }}">
                                        </div>
                                      
                                            <div class="form-group col-md-2">
                                                <label for="asthama">Asthama</label>
                                                <input type ="text" name="asthma" id="asthma" value="{{ consultation.asthma }}">
                                            </div>
                                    
                                        <div class="form-group col-md-2">
                                            <label for="menst.">Menst.</label>
                                            <input type ="text" name="menst" id="menst" value="{{ consultation.menst }}">
                                        </div>
                                        <div class="form-group col-md-2">
                                            <label for="skin">Skin</label>
                                            <input type ="text" name="skin" id="skin" value="{{ consultation.skin }}">
                                        </div>
                                        <div class="form-group col-md-2">
                                            <label for="varicosity">Varicosity</label>
                                            <input type ="text" name="varicosity" id="varicosity" value ="{{consultation.varicosity}}">
                                        </div>
                                        <div class="form-group col-md-2">
                                            <label for="allergy">Allergy</label>
                                            <input type ="text" name="allergy" id="allergy" value="{{ consultation.allergy }}">
                                        </div>
                                        <div class="form-group col-md-2">
                                            <label for="gas,hburn">Gas,H.burn.</label>
                                            <input type ="text" name="gashburn" id="gashburn" value ="{{ consultation.gashburn }}">
                                        </div>
                                        <div class="form-group col-md-2">
                                            <label for="migrain">Migrain</label>
                                            <input type ="text" name="migrain" id="migrain" value= "{{ consultation.migrain }}">
                                        </div>
                                        <div class="form-group col-md-2">
                                            <label for="crampus">Crampus</label>
                                            <input type ="text" name="crampus" id="crampus" value="{{ consultation.crampus }}">
                                        </div>
                                        <div class="form-group col-md-2">
                                            <label for="stress">Stress</label>
                                            <input type ="text" name="stress" id="stress" value="{{ consultation.stress }}">
                                        </div>
                                </div>
                                </div>
                            </div> 
                            <h3 class="text-center alert alert-info"  style="background-color: #2980B9;color: #FFFFFF;">Investigation Result</h3>
                        <div class="container mt-3" style="margin:0 auto;max-width: 95%; padding: 0 5px;" > 
                        <div class="col-md-12 form_roga_rogi">  
                            <div class="form-row">
                                        
                                              <div class="form-group col-md-4">
                                        <label for="route">Investigation Result:</label>
                                        <textarea name="investresult" class="form-control" placeholder="result of Investigation"
                                                  type="text">{{ consultation.investresult }}</textarea>
                                    </div>
                                    <div class="form-group col-md-4">
                                        <label for="route">Instruction for next visit:</label>
                                        <textarea name="instruction" class="form-control" placeholder="comments/instructions if any"
                                                  type="text">{{ consultation.instruction }}</textarea>
                                    </div> 
                                    <div class="form-group col-md-4">
                                        <button type="submit" class="btn btn-primary" style="width:200px; height: 65px;">Save Prescription</button>
                                    </div>
                                          </div></div></div>
                                          <div class="container mt-3" style="margin:0 auto;max-width: 95%; padding: 0 5px;" >  
                                            <div class="row">
                                                <div class="col-md-4 form-treatmentcontainer">
                                                    <h3 class="text-center alert alert-info" style="background-color: #2980B9;color: #FFFFFF;">Treatment Details</h3>            
                                    
        
                
                                                    <div class="form-row">
                                                        <div class="form-group col-md-12">
                                    <label for="treatmentname">Treatment Name:</label>
                                    <select class="form-control" name="treatmentname" id="treatmentname">
                                        <option value="">Select the Treatment</option>
                                        {% for treatment in treatments %}
                                        <option value="{{ treatment.id }}">{{ treatment.treatmentname }}</option>
                                        {% endfor %}
                                    </select>
                                </div>
                            </div>
                            <div class="form-row">
                                <div class="form-group col-md-12">
                                    <label for="treatmentdate">Treatment Date:</label>
                                    <input type="date" id="treatmentdate" name="treatmentdate">
                                </div>
                            </div>
                            <div class="form-row">
                                <div class="form-group col-md-12">
                                    <label for="treatmentduration">Treatment Duration:</label>
                                    <input type="text" id="treatmentduration" name="treatmentduration">
                                </div>
                            </div>
                            <div class="form-row">
                                <div class="form-group col-md-12">
                                    <button type="button" id="add-treatment-btn" class="btn btn-info" style="width:200px; height: 45px;">Add Treatment
                                    </button>
                                </div>
                            </div>
                        </div>
                        <div class="col-md-1 form-mcontainer"></div>
                        <div class="col-md-7 form-medicinecontainer">
                            <h3 class="text-center alert alert-info"  style="background-color: #2980B9;color: #FFFFFF;">Medicine Details</h3>
                                <div class="form-row">
                                <div class="form-group col-md-4">
                                    <label for="medicinename">Medicine Name:</label>
                                    <input type="text" id="itemname" name="itemname" list="medicine-list"
                                           placeholder="Medicine Name ">
                                    <datalist id="medicine-list">
                                        {% for item in items %}
                                        <option value="{{ item.itemname }}">
                                            {% endfor %}
                                    </datalist>
                                </div>
                                <div class="form-group col-md-4">
                                    <label for="route">Route of Medication:</label>
                                    <select name="route" id="route" class="form-control">
                                        <option value="" disabled selected>Select route </option>
                                        <option value="Oral">Oral</option>
                                        <option value="Topical">Topical</option>
                                        <option value="Vaginal">Nasal</option>
                                    </select>
                                </div>

                                <!--            <input type="text" id="route" name="route" placeholder="Route of medication">-->

                                <div class="form-group col-md-4">
                                    <label for="route">Freequency:</label>
                                    <!--            <input type="text" id="freequency" name="freequency" placeholder="Freequency of medication">-->
                                    <select name="freequency" id="freequency" class="form-control">
                                        <option value="" disabled selected>Select freequncy</option>
                                        <option value="Daily">Daily</option>
                                        <option value="1-0-1">1-0-1</option>
                                        <option value="2-0-2">2-0-2</option>
                                        <option value="1 Morning">1 Morning</option>
                                        <option value="1 Night">1 Night</option>
                                        <option value="2 Morning">2 Morning</option>
                                        <option value="2 Night"> 2 Night</option>
                                        <option value="Altday">Alt. Day</option>
                                        <option value="symshow">Symptom shows</option>
                                        <option value="Once Weekly">Once Weekly</option>
                                    </select>
                                </div>

                            </div>
                            <div class="form-row">
                                 <div class="form-group col-md-4">
                        <label for="medicine_method">Medicine Taken:</label><br>
                        <div class="form-check form-check-inline">
                            <input class="form-check-input" type="radio" name="medicine_method" id="ac" value="ac">
                            <label class="form-check-label" for="ac">AF</label>
                        </div>
                                     <div class="form-check form-check-inline">
                            <input class="form-check-input" type="radio" name="medicine_method" id="pc" value="pc">
                            <label class="form-check-label" for="pc">BF</label>
                        </div>
                                     </div>

                                <div class="form-row">
                                <div class="form-group col-md-12">
                                    <label for="treatmentduration">Medicine quantity</label>
                                    <input type="number" id="quantity" name="quantity">
                                </div>
                                <div class="form-group col-md-4">
                                    <button type="button" id="add-medicine-btn" class="btn btn-info">Add Medicine
                                    </button>
                                </div>
                                
                                <!-- <div class="form-group col-md-4">
                        <button type="submit" class="btn btn-primary" style="width:200px; height: 65px;">Save Prescription</button>
                    </div> -->
                            </div>
                        </div>
                    </div>
                    <!--         <div class="form-group col-md-3">-->
                    <!--            <label for="route">Investigation Result:</label>-->
                    <!--            <textarea name="investresult" class="form-control" placeholder="result of Investigation" type="text"></textarea>-->
                    <!--        </div>-->
                    <!--        <div class="form-group col-md-3">-->
                    <!--            <label for="route">Instruction for next visit:</label>-->
                    <!--            <textarea name="instruction" class="form-control" placeholder="comments/instructions if any" type="text"></textarea>-->
                    <!--        </div>-->
                    <input type="hidden" id="treatment_data" name="treatment_data" value="">
                    <input type="hidden" id="medicine_data" name="medicine_data" value="">

                    <!-- Add other prescription fields here, e.g., medication, instructions, etc. -->
<!--                    <div class="form-group col-md-3">-->
<!--                        <button type="submit" class="btn btn-primary">Save Prescription</button>-->
<!--                    </div>-->
                    <!--                 <div class="form-group col-md-3">-->
                    <!--               <button type="button" id="add-treatment-btn" class="btn btn-success">Add Treatment</button>-->
                    <!--                 </div>-->
                    <!--                 <div class="form-group col-md-3">-->
                    <!--                <button type="button" id="add-medicine-btn" class="btn btn-success">Add Medicine</button>-->
                </div> </div>         <!--                 </div>-->
        </form>
        <div class="container mt-3">
            <div class="row">
                <div class="col-md-6" >
                    <h2 style="background-color: #2980B9;color: #FFFFFF;">Treatment Plan</h2>
                    <table class="table"  style="background-color: #1F618D;color: #FFFFFF;">
                        <thead>
                        <tr>
                            <th>Treatment Name</th>
                            <th>Treatment Date</th>
                            <th>Treatment Duration</th>
                            <th>Action</th>
                        </tr>
                        </thead>
                        <tbody id="treatment-table">
                         {% for treatment in treatment_data %}
            <tr>
                <td>{{ treatment.treatmentname }}</td>
                <td>{{ treatment.treatmentdate }}</td>
                <td>{{ treatment.treatmentduration }}</td>
                <td>
                     <form method="post" action="{% url 'patientapp:delete_treatment' treatment.id %}" onsubmit="return confirm('Are you sure you want to delete this treatment?');">
        {% csrf_token %}
        <button type="submit" class="btn btn-danger">Remove</button>
                            </form></td>
            </tr>
        {% endfor %}

                        </tbody>
                    </table>
                </div>
                <div class="col-md-6">
                    <h2 style="background-color: #2980B9;color: #FFFFFF;">Medicine Data</h2>
                    <table class="table" style="background-color: #1F618D;color: #FFFFFF;">
                        <thead>
                        <tr>
                            <th>Medicine Name</th>
                            <th>Roue</th>
                            <th>Freequency</th>
                            <th>Medicine Taken</th>
                            <th>Quantity</th>
                             <th>Action</th>
                        </tr>
                        </thead>
                        <tbody id="medicine-table">
                         {% for medicine in medicine_data %}
            <tr>
                <td>{{ medicine.itemname }}</td>
                <td>{{ medicine.route }}</td>
                <td>{{ medicine.freequency }}</td>
                <td>{{ medicine.medicine_method }}</td>
                <td>{{ medicine.quantity }}</td>
               
                 <td>
                     <form method="post" action="{% url 'patientapp:delete_medicine' medicine.id %}" onsubmit="return confirm('Are you sure you want to delete this medicine?');">
        {% csrf_token %}
        <button type="submit" class="btn btn-danger">Remove</button>
                            </form></td>
            </tr>
        {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
        <script>
            $(document).ready(function() {
                var treatmentData = [];
                var medicineData = [];
                $("#add-treatment-btn").click(function() {
                    var treatmentName = $("#treatmentname option:selected").text();
                    console.log("Treatment Name:", treatmentName);

                    var treatmentDate = $("#treatmentdate").val();
                    var treatmentDuration = $("#treatmentduration").val();
                    console.log("Treatment Data:", treatmentName, treatmentDate, treatmentDuration);

                    if (treatmentName && treatmentDate && treatmentDuration) {
                        var newRow = $("<tr>");
                        newRow.append("<td>" + treatmentName + "</td>");
                        newRow.append("<td>" + treatmentDate + "</td>");
                        newRow.append("<td>" + treatmentDuration + "</td>");
                        newRow.append('<td><button class="btn btn-danger remove-row">-</button></td>');
                        $("#treatment-table").append(newRow);
                        $("#treatmentname").val("");
                        $("#treatmentdate").val("");
                        $("#treatmentduration").val("");
                         treatmentData.push({
                            treatmentname: treatmentName,
                            treatmentdate: treatmentDate,
                            treatmentduration: treatmentDuration
                        });

                    }
                });

                $("#add-medicine-btn").click(function() {
                    var medicineName = $("#itemname").val();
                    var route = $("#route").val();
                    var freequency = $("#freequency").val();
                    var medicine_method = $("input[name='medicine_method']:checked").val();
                    var quantity = $("#quantity").val();
                    console.log("Medicine Data:", medicineName, route, freequency, medicine_method,quantity);


                    if (medicineName && route && freequency && medicine_method && quantity) {
                        var newRow = $("<tr>");
                        newRow.append("<td>" + medicineName + "</td>");
                        newRow.append("<td>" + route + "</td>");
                        newRow.append("<td>" + freequency + "</td>");
                        newRow.append("<td>" + medicine_method + "</td>");
                        newRow.append("<td>" + quantity + "</td>");
                        newRow.append('<td><button class="btn btn-danger remove-row">-</button></td>');
                        $("#medicine-table").append(newRow);
                        $("#itemname").val("");
                        $("#route").val("");
                        $("#freequency").val("");
                         $("#medicine_method").val("");
                        $("#quantity").val("");
                         medicineData.push({
                            itemname: medicineName,
                            route: route,
                            freequency: freequency,
                            medicine_method: medicine_method,
                            quantity:quantity
                        });

                    }
                });

               $("#treatment-table").on("click", ".remove-row", function() {
                    $(this).closest("tr").remove();
                    treatmentData.pop();
                });

                $("#medicine-table").on("click", ".remove-row", function() {
                    $(this).closest("tr").remove();
                    medicineData.pop();

                });
                 $("#prescriptionform").submit(function () {
                    $("<input>")
                     .attr("type", "hidden")
                    .attr("name", "treatment_data")
                    .val(JSON.stringify(treatmentData))
                    .appendTo(this);

                $("<input>")
                    .attr("type", "hidden")
                    .attr("name", "medicine_data")
                    .val(JSON.stringify(medicineData))
                    .appendTo(this);
                     console.log("Treatment Data:", JSON.stringify(treatmentData));
    console.log("Medicine Data:", JSON.stringify(medicineData));

                    return true; // Allow the form to be submitted
                });
            });
        </script>
        {% endblock %}