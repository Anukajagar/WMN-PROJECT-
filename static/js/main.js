document.addEventListener('DOMContentLoaded', () => {
    const tableBody = document.getElementById('attendance-tbody');
    const refreshBtn = document.getElementById('refresh-btn');
    const presentCount = document.getElementById('kpi-present');
    const lastUpdate = document.getElementById('kpi-time');

    let previousDataCount = 0;

    // Helper function to get initials for avatar
    const getInitials = (name) => {
        return name.split(' ').map(n => n[0]).join('').toUpperCase().substring(0, 2);
    };

    // Helper function to format time
    const formatTime = (timeString) => {
        // Simple formatter, can be expanded
        return timeString;
    };

    const fetchAttendance = async () => {
        try {
            refreshBtn.classList.add('spinning');
            
            const response = await fetch('/api/attendance');
            const result = await response.json();

            if (result.status === 'success') {
                const logs = result.data;
                
                // Update KPIs
                const today = new Date().toISOString().split('T')[0];
                const todayCount = logs.filter(log => log.date === today).length;
                
                // Animate count if it changed
                if (todayCount !== parseInt(presentCount.innerText)) {
                    presentCount.innerText = todayCount;
                    presentCount.style.animation = 'none';
                    presentCount.offsetHeight; // trigger reflow
                    presentCount.style.animation = 'pulse 0.5s ease';
                }

                const now = new Date();
                lastUpdate.innerText = now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second:'2-digit' });

                // Render Table
                if (logs.length === 0) {
                    tableBody.innerHTML = `
                        <tr class="empty-state">
                            <td colspan="4">No attendance records found.</td>
                        </tr>
                    `;
                } else {
                    tableBody.innerHTML = '';
                    logs.forEach((log, index) => {
                        const tr = document.createElement('tr');
                        // Add animation class to new rows if the count increased
                        if (logs.length > previousDataCount && index === 0) {
                            tr.classList.add('new-row');
                        }
                        
                        tr.innerHTML = `
                            <td>
                                <div class="student-name">
                                    <div class="student-avatar" style="background: hsl(${Math.random() * 360}, 70%, 50%)">
                                        ${getInitials(log.student_name)}
                                    </div>
                                    ${log.student_name}
                                </div>
                            </td>
                            <td>${log.date}</td>
                            <td>${formatTime(log.time)}</td>
                            <td><span class="status-badge">Present</span></td>
                        `;
                        tableBody.appendChild(tr);
                    });
                }
                
                previousDataCount = logs.length;
            }
        } catch (error) {
            console.error('Error fetching attendance:', error);
            // Optionally show error state in UI
        } finally {
            setTimeout(() => {
                refreshBtn.classList.remove('spinning');
            }, 500); // Minimum spin time for visual feedback
        }
    };

    // Initial fetch
    fetchAttendance();

    // Refresh button click
    refreshBtn.addEventListener('click', fetchAttendance);

    // Auto-refresh every 5 seconds (Real-time polling simulation)
    setInterval(fetchAttendance, 5000);
});
