// QACMF Main JavaScript

$(document).ready(function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'))
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl)
    });

    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        $('.alert').fadeOut('slow');
    }, 5000);

    // Confirm delete actions
    $('.delete-confirm').on('click', function(e) {
        e.preventDefault();
        var url = $(this).attr('href');
        var message = $(this).data('confirm') || 'Are you sure you want to delete this item?';
        
        if (confirm(message)) {
            if ($(this).data('method') === 'POST') {
                var form = $('<form>', {
                    'method': 'POST',
                    'action': url
                });
                form.append($('<input>', {
                    'type': 'hidden',
                    'name': 'csrf_token',
                    'value': $('meta[name="csrf-token"]').attr('content')
                }));
                form.appendTo('body').submit();
            } else {
                window.location.href = url;
            }
        }
    });

    // Algorithm submission form - multi-step
    var currentStep = 1;
    var totalSteps = $('.algorithm-form .step').length;

    function showStep(step) {
        $('.algorithm-form .step').removeClass('active');
        $('.algorithm-form .step[data-step="' + step + '"]').addClass('active');
        
        $('.step-indicator .step-item').removeClass('active');
        for (var i = 1; i <= step; i++) {
            $('.step-indicator .step-item[data-step="' + i + '"]').addClass('active');
        }
        
        // Update buttons
        if (step === 1) {
            $('#prevStep').hide();
        } else {
            $('#prevStep').show();
        }
        
        if (step === totalSteps) {
            $('#nextStep').hide();
            $('#submitForm').show();
        } else {
            $('#nextStep').show();
            $('#submitForm').hide();
        }
    }

    $('#nextStep').on('click', function() {
        if (currentStep < totalSteps) {
            currentStep++;
            showStep(currentStep);
        }
    });

    $('#prevStep').on('click', function() {
        if (currentStep > 1) {
            currentStep--;
            showStep(currentStep);
        }
    });

    // API endpoint builder
    var endpointCount = 0;
    $('#addEndpoint').on('click', function() {
        endpointCount++;
        var endpointHtml = `
            <div class="endpoint-item border rounded p-3 mb-3" data-endpoint="${endpointCount}">
                <div class="row">
                    <div class="col-md-6">
                        <label class="form-label">Endpoint Path</label>
                        <input type="text" class="form-control" name="endpoint_path_${endpointCount}" placeholder="/encrypt">
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">HTTP Method</label>
                        <select class="form-select" name="endpoint_method_${endpointCount}">
                            <option value="POST">POST</option>
                            <option value="GET">GET</option>
                            <option value="PUT">PUT</option>
                            <option value="DELETE">DELETE</option>
                        </select>
                    </div>
                </div>
                <div class="mt-2">
                    <label class="form-label">Description</label>
                    <input type="text" class="form-control" name="endpoint_description_${endpointCount}">
                </div>
                <div class="mt-2">
                    <label class="form-label">Request Schema (JSON)</label>
                    <textarea class="form-control" name="endpoint_request_${endpointCount}" rows="3"></textarea>
                </div>
                <div class="mt-2">
                    <label class="form-label">Response Schema (JSON)</label>
                    <textarea class="form-control" name="endpoint_response_${endpointCount}" rows="3"></textarea>
                </div>
                <button type="button" class="btn btn-sm btn-danger mt-2 remove-endpoint">Remove</button>
            </div>
        `;
        $('#endpointsList').append(endpointHtml);
        $('#endpoint_count').val(endpointCount);
    });

    $(document).on('click', '.remove-endpoint', function() {
        $(this).closest('.endpoint-item').remove();
    });

    // Real-time health check
    function updateHealthStatus() {
        $('.health-check-btn').each(function() {
            var btn = $(this);
            var deploymentId = btn.data('deployment-id');
            
            $.ajax({
                url: '/api/v1/deployments/' + deploymentId + '/health',
                method: 'GET',
                headers: {
                    'X-API-Key': btn.data('api-key')
                },
                success: function(data) {
                    var statusBadge = btn.siblings('.health-status');
                    statusBadge.removeClass('badge-success badge-warning badge-danger badge-secondary');
                    
                    switch(data.status) {
                        case 'healthy':
                            statusBadge.addClass('badge-success').text('Healthy');
                            break;
                        case 'warning':
                            statusBadge.addClass('badge-warning').text('Warning');
                            break;
                        case 'error':
                            statusBadge.addClass('badge-danger').text('Error');
                            break;
                        default:
                            statusBadge.addClass('badge-secondary').text('Unknown');
                    }
                }
            });
        });
    }

    // Update health status every 30 seconds
    if ($('.health-check-btn').length > 0) {
        updateHealthStatus();
        setInterval(updateHealthStatus, 30000);
    }

    // Copy API key to clipboard
    $('.copy-api-key').on('click', function() {
        var apiKey = $(this).data('api-key');
        navigator.clipboard.writeText(apiKey).then(function() {
            var btn = $(this);
            var originalText = btn.text();
            btn.text('Copied!');
            setTimeout(function() {
                btn.text(originalText);
            }, 2000);
        }.bind(this));
    });

    // System maintenance mode toggle
    $('#maintenanceToggle').on('change', function() {
        var enabled = $(this).is(':checked');
        
        $.ajax({
            url: '/admin/system/maintenance',
            method: 'POST',
            contentType: 'application/json',
            data: JSON.stringify({ enabled: enabled }),
            headers: {
                'X-CSRFToken': $('meta[name="csrf-token"]').attr('content')
            },
            success: function(data) {
                if (data.success) {
                    showNotification(data.message, 'success');
                }
            },
            error: function() {
                showNotification('Failed to toggle maintenance mode', 'error');
                $('#maintenanceToggle').prop('checked', !enabled);
            }
        });
    });

    // Service management
    $('.service-action').on('click', function() {
        var btn = $(this);
        var service = btn.data('service');
        var action = btn.data('action');
        
        btn.prop('disabled', true);
        btn.html('<span class="spinner-border spinner-border-sm"></span> Processing...');
        
        $.ajax({
            url: '/admin/system/service/' + service + '/' + action,
            method: 'POST',
            headers: {
                'X-CSRFToken': $('meta[name="csrf-token"]').attr('content')
            },
            success: function(data) {
                if (data.success) {
                    showNotification(data.message, 'success');
                    setTimeout(function() {
                        location.reload();
                    }, 1000);
                }
            },
            error: function() {
                showNotification('Service operation failed', 'error');
            },
            complete: function() {
                btn.prop('disabled', false);
                btn.html(action.charAt(0).toUpperCase() + action.slice(1));
            }
        });
    });

    // Show notification
    function showNotification(message, type) {
        var alertClass = type === 'error' ? 'alert-danger' : 'alert-' + type;
        var notification = $('<div class="alert ' + alertClass + ' alert-dismissible fade show" role="alert">' +
            message +
            '<button type="button" class="btn-close" data-bs-dismiss="alert"></button>' +
            '</div>');
        
        $('.container').first().prepend(notification);
        
        setTimeout(function() {
            notification.fadeOut('slow', function() {
                notification.remove();
            });
        }, 5000);
    }

    // Algorithm filter
    $('#algorithmTypeFilter').on('change', function() {
        var type = $(this).val();
        var url = new URL(window.location);
        
        if (type) {
            url.searchParams.set('type', type);
        } else {
            url.searchParams.delete('type');
        }
        
        window.location = url.toString();
    });

    // Search functionality
    $('#searchForm').on('submit', function(e) {
        e.preventDefault();
        var query = $('#searchInput').val();
        var url = new URL(window.location);
        
        if (query) {
            url.searchParams.set('q', query);
        } else {
            url.searchParams.delete('q');
        }
        
        window.location = url.toString();
    });

    // Chart.js initialization for dashboards
    if ($('#deploymentHealthChart').length > 0) {
        var ctx = document.getElementById('deploymentHealthChart').getContext('2d');
        var healthData = $('#deploymentHealthChart').data('health-data');
        
        new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Healthy', 'Warning', 'Error'],
                datasets: [{
                    data: [healthData.healthy, healthData.warning, healthData.error],
                    backgroundColor: ['#198754', '#ffc107', '#dc3545']
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false
            }
        });
    }
}); 