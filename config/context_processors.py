def user_context(request):
    if not request.user.is_authenticated:
        return {}
    
    context = {
        'user_profile': None,
        'user_company': None,
    }
    
    try:
        # Accessing the reverse OneToOne relation raises an exception if missing
        profile = request.user.employee_profile
        context['user_profile'] = profile
        context['user_company'] = profile.company
    except Exception:
        pass
        
    return context
