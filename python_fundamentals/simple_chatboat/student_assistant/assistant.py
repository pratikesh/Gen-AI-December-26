def get_response(questions):
    questions = questions.lower().strip();
    
    if not questions:
        return "please enter a questions"
        
    if 'about' in questions:
        return 'College is best in the city, For more information you can check the college official website'
        
    if 'course' in questions:
        return "CHeck college website and open course sections for more course details"
        
    if 'contact' in questions:
        return "You can contact us on 7021456220"
        
    if 'admission' in questions:
        return 'For admission related queries, you can contact on the 1234567892 number'
        
    
