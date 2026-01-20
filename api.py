from flask import Flask, request, jsonify
from flask_cors import CORS
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings
import requests

app = Flask(__name__)
CORS(app)

# COMPREHENSIVE UNIVERSITY DATA - All Categories
all_texts = [
    "university name is National Engineering College,Kovilpati"
    # === HOSTEL INFORMATION ===
    "hostel_rules Students must return before 10 PM. Visitors allowed till 7 PM. ID card mandatory at entry. No pets allowed in hostel premises. Quiet hours from 11 PM to 6 AM. Room inspections monthly.",
    "hostel_fees Hostel accommodation fee is Rs 50000 per year. This includes room rent and basic amenities. AC rooms available at Rs 70000 per year. Single occupancy Rs 80000 per year. Security deposit Rs 10000 refundable.",
    "hostel_facilities Each room has bed study table chair cupboard. Common areas include TV room recreation room. WiFi available 24x7. Laundry facility available. Water cooler on each floor. Generator backup. 24x7 security.",
    
    # === LIBRARY INFORMATION ===
    "library_rules Open from 8 AM to 9 PM on weekdays. Saturday 9 AM to 6 PM. Sunday closed. ID card required for entry. Maximum 5 books per student for 14 days. Late fee Rs 5 per day per book. Silent study zone on 2nd floor. Group discussion room on 3rd floor.",
    "library_facilities Central library has 50000 books. Digital library access to IEEE ACM journals. 100 seating capacity in reading hall. Separate reference section. Photocopy and printing facility. Online catalog system. Magazine and newspaper section.",
    "library_fees Library fee is Rs 2000 per year included in tuition. Lost book replacement cost varies. Printing charges Rs 2 per page black and white Rs 5 per page color.",
    
    # === EVENTS AND ACTIVITIES ===
    "events AI Workshop on October 25 by industry experts. Robotics Expo on November 10 with project demonstrations. Annual Cultural Fest December 5-7 with celebrity performances. Career Fair November 20 with 50 plus companies. Tech Hackathon December 15 with prizes. Sports Day January 10. Alumni Meet February 5.",
    "cultural_activities Drama Society stages plays twice a year. Music concerts every month. Dance competitions during festivals. Photography exhibitions quarterly. Literary fest in February. Fashion show during cultural fest.",
    
    # === DEPARTMENTS AND PROGRAMS ===
    "departments_offered Computer Science and Engineering. Electronics and Communication Engineering. Mechanical Engineering. Civil Engineering. Business Administration MBA. Biotechnology. Applied Sciences includes Mathematics Physics Chemistry. Humanities and Languages.",
    
    # === COMPUTER SCIENCE COURSES ===
    "courses_cs_core Data Structures and Algorithms. Object Oriented Programming. Database Management Systems. Operating Systems. Computer Networks. Software Engineering. Compiler Design. Computer Architecture.",
    "courses_cs_elective Machine Learning and Deep Learning. Artificial Intelligence. Web Development using MERN stack. Mobile App Development Android iOS. Cloud Computing AWS Azure. Cybersecurity and Ethical Hacking. Internet of Things. Blockchain Technology. Natural Language Processing. Computer Vision.",
    
    # === ELECTRONICS COURSES ===
    "courses_ece Digital Electronics and Logic Design. Signal Processing. Communication Systems analog and digital. VLSI Design. Embedded Systems and Microcontrollers. Microprocessors and Assembly Language. Control Systems. Analog Circuit Design. Power Electronics. Wireless Communication.",
    
    # === MECHANICAL COURSES ===
    "courses_mech Thermodynamics. Fluid Mechanics and Hydraulics. Manufacturing Technology. CAD CAM Computer Aided Design and Manufacturing. Automobile Engineering. Industrial Robotics. Machine Design. Heat Transfer. Materials Science and Metallurgy. Production Planning.",
    
    # === ADMISSION PROCESS ===
    "admission_process Online application portal opens in May every year. Entrance exam conducted in June. Merit list based on entrance exam and 12th marks announced in July. Counseling sessions scheduled in August. Document verification at the time of admission. Admission fee payment deadline end of August. Late admissions accepted till September 15 with late fee.",
    "admission_eligibility For BTech programs minimum 60 percent in 12th with Physics Chemistry Mathematics. For MBA graduation with 50 percent marks. For MTech BTech degree with valid GATE score.",
    
    # === COMPLETE FEE STRUCTURE ===
    "fees_btech Tuition fee Rs 80000 per year for all BTech programs. Semester fee Rs 40000 per semester. Total 8 semesters for 4 year program. Lab fee Rs 10000 per year. Development fee Rs 5000 per year.",
    "fees_hostel_mess Hostel accommodation Rs 50000 per year for shared room. Mess charges Rs 40000 per year for 3 meals daily. AC room additional Rs 20000. Single room Rs 80000 per year. Total hostel and mess around Rs 90000 per year.",
    "fees_other Examination fee Rs 5000 per semester. Library fee Rs 2000 per year. Sports fee Rs 3000 per year. Medical insurance Rs 1000 per year. Bus pass Rs 2000 per month optional. Caution deposit Rs 10000 one time refundable.",
    "fees_total Total annual cost for BTech with hostel is approximately Rs 1.8 to 2 lakhs. This includes tuition hostel mess and other charges. Payment can be made semester wise. Loan facilities available through partner banks.",
    
    # === SCHOLARSHIPS AND FINANCIAL AID ===
    "scholarships Merit scholarship for top 10 percent students covers 50 percent of tuition fee. SC ST scholarship available through government portal. Sports quota scholarships for state and national level players. Need based financial aid for economically weaker students annual income below 2.5 lakhs. Research scholarships for PhD students Rs 31000 per month. Alumni endowment scholarships.",
    
    # === EXAMINATION SYSTEM ===
    "exam_schedule Mid semester exams in October 15-20 and March 15-20. End semester exams in December 10-20 and May 10-20. Results announced within 2 weeks of exam completion. Revaluation requests accepted within 5 days of result declaration. Supplementary exams for failed students in January and June.",
    "grading_system CGPA based grading on 10 point scale. Minimum 5 CGPA required to pass each semester. Final degree classification based on cumulative CGPA. First class with distinction above 8.5 CGPA. First class 6.5 to 8.5 CGPA.",
    
    # === PLACEMENT STATISTICS ===
    "placement_stats Average package 6 LPA last year. Highest package 25 LPA offered by Microsoft. Top recruiters include TCS Infosys Wipro Amazon Google Microsoft Cognizant Accenture. Overall placement rate 85 percent. Dream companies visit for campus recruitment every year.",
    "placement_training Pre placement training from final year. Resume building and soft skills workshops. Mock interviews and group discussions. Aptitude and coding test preparation. Industry experts conduct training sessions. 100 percent students participate in placement drives.",
    
    # === STUDENT CLUBS ===
    "clubs_technical Coding Club organizes hackathons weekly coding contests and workshops. Robotics Club builds projects and participates in national competitions. AI ML Club conducts seminars and hands on sessions. Web Development Club creates websites for college events.",
    "clubs_cultural Drama Society stages plays twice yearly. Music Club hosts concerts and jam sessions. Dance Club performs at all major events. Photography Club conducts workshops and photo walks. Literary Club organizes debates poetry and writing competitions.",
    "clubs_others Entrepreneurship Cell invites startup founders and organizes pitch competitions. Social Service Club does community outreach and blood donation camps. Environmental Club conducts tree plantation drives. Sports Club organizes inter college tournaments.",
    
    # === CAFETERIA AND FOOD ===
    "cafeteria_menu Breakfast 7-9 AM options include idli dosa paratha poha bread jam tea coffee milk. Lunch 12-2 PM full meals with rice dal 2 vegetables chapati salad curd. Dinner 7-9 PM similar to lunch with variety. Snacks all day samosa pakora sandwich maggi cold drinks. Special meals on weekends include biryani paneer dishes Chinese food. Both pure vegetarian and non vegetarian options available in separate counters.",
    "cafeteria_facilities Main cafeteria seats 200 students. Food court with multiple stalls. Juice center. Ice cream parlor. Night canteen open till midnight. Hygienic food preparation. Reasonable prices subsidized by college.",
    
    # === TRANSPORT FACILITY ===
    "transport_buses College buses from 15 routes covering entire city and nearby towns. Morning pickup timings 7 AM and 8 AM from designated stops. Evening return trips 5 PM and 6 PM after classes. Separate buses for girls hostel students with female attendant. AC buses available on select premium routes. Monthly bus pass Rs 2000 covers all routes. GPS tracking enabled on all buses. Parents can track bus location through mobile app.",
    
    # === WIFI AND INTERNET ===
    "wifi_policy Free WiFi across entire campus including hostels library academic buildings. Fiber optic connection with 100 Mbps speed. Login required using student ID and password. No torrents or illegal downloads allowed strictly monitored. Available 24x7 in hostels library labs. Separate guest network for visitors. Fair usage policy 10 GB per day per user. Additional data packs available.",
    
    # === FACULTY AND TEACHING ===
    "faculty_information Highly qualified faculty with PhD degrees and industry experience. Student teacher ratio maintained at 15 to 1. Regular faculty development programs and workshops. Guest lectures by industry experts and alumni. Research collaborations with IITs and international universities. Faculty mentoring system where each faculty guides 15-20 students.",
    "teaching_methodology Blend of traditional classroom and modern teaching methods. Use of smart boards and projectors. Hands on laboratory sessions. Industry oriented projects and internships. Online learning resources and recorded lectures. Regular assignments and quizzes. Doubt clearing sessions after class hours.",
    
    # === CAMPUS FACILITIES ===
    "campus_infrastructure 100 acre green campus with modern buildings. Central library with 50000 books and journals. State of art computer labs with 500 systems. Well equipped laboratories for all engineering branches. Auditorium with 1000 seating capacity. Seminar halls and conference rooms. Medical center with full time doctor and nurse. ATM and banking facilities on campus. Stationery and photocopy shop. Multiple cafeterias and food courts. Ample parking for two wheelers and four wheelers. 24x7 security with CCTV surveillance.",
    "sports_facilities Football ground with floodlights for night matches. Basketball court indoor and outdoor. 6 indoor badminton courts with wooden flooring. Table tennis room with 4 tables. Modern gym with cardio and weight training equipment. Cricket nets and practice ground. 25 meter swimming pool. Volleyball court. 400 meter athletic track. Coaching provided for all sports. Annual sports day and inter college tournaments.",
    
    # === STUDENT FEEDBACK ===
    "feedback_positive_101 Professors in the Computer Science department are very friendly and always available for doubts. Their teaching methodology is excellent and they encourage innovation.",
    "feedback_positive_102 Sports facilities are outstanding and well maintained. Coaching is provided free of cost. Really appreciate the infrastructure.",
    "feedback_positive_103 The placement cell is very supportive and provides excellent training. Mock interviews and resume workshops were very helpful. Got placed in dream company.",
    "feedback_positive_104 Cultural fest was amazing this year with great organization and celebrity performances. Events were well coordinated and participation was high.",
    "feedback_positive_105 Campus cleanliness has improved significantly. The green campus initiative and regular maintenance is commendable.",
    
    "feedback_improvement_101 The food quality in hostel cafeteria needs improvement especially dinner items. Variety is limited and taste could be better. Mess committee should take feedback seriously.",
    "feedback_improvement_102 WiFi speed is insufficient during peak evening hours. Need faster internet connection and better routers in hostel blocks. Many students face connectivity issues.",
    "feedback_improvement_103 Library should have more computer science reference books and latest editions. Many popular books are outdated or not available.",
    "feedback_improvement_104 Need more coding competitions and industry collaboration events. More hackathons and workshops by companies would be beneficial.",
    "feedback_improvement_105 Hostel rooms need better ventilation especially in summer. More fans should be installed and AC rooms should be affordable.",
    "feedback_improvement_106 Bus timings should be more flexible especially on weekends. More trips needed during exam time and for late evening classes.",
    "feedback_improvement_107 Lab equipment in some departments is outdated. Need modern computers faster systems and latest software licenses.",
]

# Load model and ChromaDB
print("Loading sentence transformer model...")
model = SentenceTransformer('all-MiniLM-L6-v2')
client = chromadb.Client(Settings(anonymized_telemetry=False))

# Create fresh embeddings
print("Creating embeddings for all data...")
embeddings = model.encode(all_texts)

# Reset collection
try:
    client.delete_collection(name="university_chunks")
except:
    pass

collection = client.create_collection(name="university_chunks")
for ix, text in enumerate(all_texts):
    collection.add(ids=[str(ix)], documents=[text], embeddings=[embeddings[ix]])

print(f" Loaded {len(all_texts)} data points into knowledge base!")

def semantic_search(query, k=5):  # Increased from 3 to 5 for better context
    query_embedding = model.encode([query])[0]
    results = collection.query(query_embeddings=[query_embedding], n_results=k)
    return results['documents'][0]

def generate_answer_deepseek(query, context_chunks):
    context = '\n\n'.join(context_chunks)  # Better formatting
    prompt = f"""You are a helpful university assistant. Answer the student's question accurately using ONLY the information provided below. Be specific and mention numbers, dates, and details when available.

University Information:
{context}

Student Question: {query}

Answer (be concise and specific):"""
    
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": "Bearer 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",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost",
        "X-Title": "University AI Agent"
    }
    json_data = {
        "model": "deepseek/deepseek-chat",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 300,
        "temperature": 0.3,
    }
    resp = requests.post(url, headers=headers, json=json_data)
    if resp.status_code == 200:
        return resp.json()['choices'][0]['message']['content']
    else:
        return f"API error: {resp.status_code}"

@app.route('/query', methods=['POST'])
def handle_query():
    data = request.json
    user_query = data.get('query')
    if not user_query:
        return jsonify({"error": "No query provided"}), 400
    
    matched_chunks = semantic_search(user_query)
    answer = generate_answer_deepseek(user_query, matched_chunks)
    return jsonify({"query": user_query, "answer": answer})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
