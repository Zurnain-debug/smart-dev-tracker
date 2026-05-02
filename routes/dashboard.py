from flask import Blueprint, jsonify
from middleware.auth_middleware import token_required
from models.task_model import Task

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/api/dashboard')

@dashboard_bp.route('', methods=['GET'])
@token_required
def get_dashboard(user_id):
    """Get dashboard analytics"""
    try:
        # Fetch all tasks for the user
        tasks = Task.find_by_user(user_id)

        # Calculate statistics
        total_tasks = len(tasks)
        completed_tasks = len([task for task in tasks if task['status'] == 'completed'])
        pending_tasks = len([task for task in tasks if task['status'] == 'pending'])

        # Calculate productivity score
        productivity = 0 if total_tasks == 0 else round((completed_tasks / total_tasks) * 100)

        # Get suggestion based on productivity
        suggestion = 'Improve consistency'
        if 50 <= productivity <= 80:
            suggestion = 'Good progress'
        elif productivity > 80:
            suggestion = 'Excellent performance'

        return jsonify({
            'totalTasks': total_tasks,
            'completedTasks': completed_tasks,
            'pendingTasks': pending_tasks,
            'productivity': productivity,
            'suggestion': suggestion
        }), 200

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'message': 'Failed to load dashboard analytics'}), 500
