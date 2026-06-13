<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Post extends Model
{
    protected $table = 'posts';
    
    public $timestamps = false;
    
    protected $fillable = [
        'source_url',
        'content',
        'media_url',
        'page_name',
        'post_date',
        'classification'
    ];
    
    protected $casts = [
        'post_date' => 'datetime',
    ];
}
