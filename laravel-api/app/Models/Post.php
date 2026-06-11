<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Post extends Model
{
    /**
     * The table associated with the model.
     */
    protected $table = 'posts';

    /**
     * The attributes that are mass assignable.
     */
    protected $fillable = [
        'source_url',
        'content',
        'media_url',
        'page_name',
        'post_date',
        'classification'
    ];

    /**
     * The attributes that should be cast.
     */
    protected $casts = [
        'post_date' => 'datetime',
        'created_at' => 'datetime',
        'updated_at' => 'datetime',
    ];

    /**
     * Scope a query to only include information posts.
     */
    public function scopeInformation($query)
    {
        return $query->where('classification', 'information');
    }

    /**
     * Scope a query to only include incident posts.
     */
    public function scopeIncident($query)
    {
        return $query->where('classification', 'incident');
    }

    /**
     * Scope a query to filter by classification type.
     */
    public function scopeByType($query, $type)
    {
        if (in_array($type, ['information', 'incident'])) {
            return $query->where('classification', $type);
        }
        return $query;
    }
}
